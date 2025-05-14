import ast
import json
import re
import PyPDF2
import docx2txt
import mimetypes
from io import BytesIO
from .shared import get_ai_response
##############################################################################################


"""
function: Normalize keys in the parsed JSON and ensure the output has specific structure.
"""
def normalize_keys(parsed_json):
    """
    Normalize keys in the parsed JSON and ensure the output has specific structure.

    Rules:
    - Keys starting with "sc" → "score" (float)
    - Keys starting with "im" → "improvements" (list of str)
    - Keys starting with "st" → "strengths" (list of str)
    - All keys are made lowercase before matching
    """
    result = {
        "score": 0.0,
        "strengths": [],
        "improvements": []
    }

    for key, value in parsed_json.items():
        key = key.lower()

        if key.startswith("sc"):
            try:
                result["score"] = float(value)
            except (ValueError, TypeError):
                result["score"] = 0.0

        elif key.startswith("im"):
            if isinstance(value, list):
                result["improvements"] = [str(v) for v in value]
            else:
                result["improvements"] = [str(value)]

        elif key.startswith("st"):
            if isinstance(value, list):
                result["strengths"] = [str(v) for v in value]
            else:
                result["strengths"] = [str(value)]

    return result


"""
function: Sanitize AI response content from OpenAI
"""
def sanitize_ai_response_content(response_content):
    """
    Cleans AI-generated content and attempts to convert it into a valid JSON object.
    Then normalizes keys using `normalize_keys()`.

    Steps:
    1. Remove Markdown formatting like ```json or ```
    2. Attempt json.loads
    3. If that fails, apply a series of regex-based cleanup steps:
       - Replace single quotes with double quotes
       - Remove trailing commas
       - Fix malformed list strings like: ["str1 → ["str1"]
       - Ensure list items are quoted
       - Close unclosed brackets and braces
       - Wrap in outer {} if missing
       - Quote unquoted object keys
    4. Attempt to parse again using json.loads or ast.literal_eval
    5. If all succeeds, normalize and return
    """

    # Step 1: Remove markdown-style code fencing
    content = response_content.strip()
    if content.startswith("```json") and content.endswith("```"):
        content = re.sub(r"^```json\s*|\s*```$", "", content.strip(), flags=re.DOTALL)
    elif content.startswith("```") and content.endswith("```"):
        content = re.sub(r"^```\s*|\s*```$", "", content.strip(), flags=re.DOTALL)

    # Step 2: Try parsing as JSON directly
    try:
        parsed = json.loads(content)
        return normalize_keys(parsed)
    except json.JSONDecodeError:
        pass  # Proceed to fix content

    # Step 3: Apply fixups

    # Replace single quotes with double quotes
    content = content.replace("'", '"')

    # Fix malformed list string like: ["str1  →  ["str1"]
    content = re.sub(r'\[\s*"([^"]+?)\s*(?<!")\]', r'["\1"]', content)

    # Issue Fix: Remove extra commas or unbalanced array items:
    content = re.sub(r'(\[\s*)(".*?")(\s*,\s*")', r'\1\2\3', content)
    content = re.sub(r'(\[\s*")([^"]+)(?=\s*,)', r'\1\2', content)
    content = re.sub(r'(\[\s*"[^"]*")(\s*,)', r'\1\2', content)
    content = re.sub(r'(\[\s*")([^"]+)(?=\s*,\s*")', r'\1\2', content)

    # Additional fixes for malformed lists
    content = re.sub(r'(\[\s*"[^"]+?)\s*(?=\])', r'\1"]', content)
    content = re.sub(r'\[\s*([^\[\]]*?)\s*(?=\])', r'["\1"]', content)

    # Remove trailing commas before closing brackets/braces
    content = re.sub(r",\s*([\]}])", r"\1", content)

    # ✅ ADDED FIX: Quote unquoted object keys (e.g., {name: "John"} → {"name": "John"})
    # Fixes unquoted keys in object-like dictionaries
    content = re.sub(r'(?<!")(\b[a-zA-Z_][a-zA-Z0-9_]*\b)(?=\s*:)', r'"\1"', content)

    # ✅ ADDED FIX: Wrap in outer {} if not already a valid object
    # Fixes missing top-level object braces
    trimmed = content.strip()
    if not (trimmed.startswith("{") and trimmed.endswith("}")):
        content = f"{{{trimmed}}}"

    # Best-effort fix: Quote unquoted list items (e.g., [item1, item2] → ["item1", "item2"])
    def fix_unquoted_list_items(match):
        inner = match.group(1)
        items = [item.strip() for item in inner.split(',')]
        fixed = []
        for item in items:
            if not (item.startswith('"') and item.endswith('"')):
                item = f'"{item.strip("\"\'")}"'
            fixed.append(item)
        return f"[{', '.join(fixed)}]"

    content = re.sub(r"\[\s*([^\[\]]+?)\s*\]", fix_unquoted_list_items, content)

    # Count and close unbalanced square brackets []
    open_brackets = content.count('[')
    close_brackets = content.count(']')
    if open_brackets > close_brackets:
        content += ']' * (open_brackets - close_brackets)

    # Count and close unbalanced curly braces {}
    open_braces = content.count('{')
    close_braces = content.count('}')
    if open_braces > close_braces:
        content += '}' * (open_braces - close_braces)

    # Step 4: Try parsing again using json.loads
    try:
        parsed = json.loads(content)
        return normalize_keys(parsed)
    except json.JSONDecodeError:
        pass

    # Step 5: Final fallback using ast.literal_eval (safer than eval)
    try:
        parsed = ast.literal_eval(content)
        if isinstance(parsed, dict):
            return normalize_keys(parsed)
        else:
            raise ValueError("Final parsed result is not a dictionary")
    except Exception as e:
        raise ValueError(f"Failed to clean and parse response: {e}")






"""
Class to analyze a resume against a job description
"""
class ResumeAnalyzer:
    def extract_text(self, file):
        file_type, _ = mimetypes.guess_type(file.name)
        file.seek(0)  # Reset file pointer
        
        if file_type == 'application/pdf':
            try:
                reader = PyPDF2.PdfReader(BytesIO(file.read()))
                text = "\n".join([page.extract_text() for page in reader.pages])
                return text
            except Exception as e:
                raise Exception(f"Error reading PDF - {e}")
        
        elif file_type in ['application/msword', 'application/vnd.openxmlformats-officedocument.wordprocessingml.document']:
            try:
                return docx2txt.process(BytesIO(file.read()))
            except Exception as e:
                raise Exception(f"Error reading DOCX - {e}")
        
        else:
            raise Exception("Unsupported file type")

    def analyze_resume(self, resume_text, job_description):
        """
        Analyze the resume text against the job description using OpenAI.
        """
        
        prompt = f"""
            You are an expert career advisor. Your task is to analyze the following resume and job description to provide a detailed assessment of how well the resume matches the job requirements.

            1. Provide a matching score out of 10 based on the overall fit between the resume and the job description. Take into account skills, experience, education, and relevant qualifications.
            2. Identify the key strengths of the candidate based on the resume. Focus on skills, accomplishments, and experience that are relevant to the job description.
            3. Suggest areas for improvement, highlighting missing skills, experience, or qualifications that would strengthen the resume for this particular role.
            4. Be specific with your recommendations, including the inclusion of relevant technologies, skills, or experiences that should be highlighted or added to the resume.
            5. Provide your response in a well-structured JSON format as follows:

            {{
                "score": 0.0,
                "strengths": [ "strength1", "strength2", "strength3", "strength4", "strength5", "strength6", "strength7", "strength8", "strength9", "strength10" ],
                "improvements": [ "improvement1", "improvement2", "improvement3", "improvement4", "improvement5", "improvement6", "improvement7", "improvement8", "improvement9", "improvement10" ]
            }}

            Resume:
            {resume_text.replace('\n', ' ').replace('"', '\\"')}

            Job Description:
            {job_description.replace('\n', ' ').replace('"', '\\"')}
        """

        
        try:
            print("Analyzing resume...")
            response_content = get_ai_response(prompt)
            
            print("\n")
            print("\n==============================================\n")
            print("\n\n\nresponse content: \n", response_content)
            print("\n==============================================\n")
            print("\n")

            cleaned_content = sanitize_ai_response_content(response_content)

            print("\n")
            print("\n==============================================\n")
            print("\ncleaned content: \n", cleaned_content)
            print("\n==============================================\n")
            print("\n")

            return cleaned_content
        except json.JSONDecodeError as e:
            raise Exception(f"Error analyzing resume: {e}")
        except Exception as e:
            print(f"Error analyzing resume: {e}")
            raise Exception(f"Error analyzing resume: {e}")

    def compare_multiple_resumes(self, resumes_data, job_description):
        """
        Compare multiple resumes against a job description and return the best match.
        Args:
            resumes_data: A list of dictionaries containing resume data
            job_description: The job description to compare the resumes against
        Returns:
            A dictionary containing the analyses and the best match
        """
        analyses = []
        best_score = -1
        best_resume = None
        
        for resume in resumes_data:
            try:
                analysis = self.analyze_resume(resume['text'], job_description)
                analysis['resume_id'] = resume['id']
                analyses.append(analysis)
                
                if analysis['score'] > best_score:
                    best_score = analysis['score']
                    best_resume = resume['id']
            
            except Exception as e:
                raise Exception(f"Error processing resume {resume['id']}: {e}")
        
        return {
            "analyses": analyses,
            "best_match": best_resume
        }
