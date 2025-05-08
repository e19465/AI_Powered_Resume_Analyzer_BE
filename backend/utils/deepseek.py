import json
from openai import OpenAI
from django.conf import settings
import PyPDF2
import docx2txt
import mimetypes
from io import BytesIO
from rest_framework.exceptions import ValidationError
##############################################################################################

# Initialize the OpenAI client
client = OpenAI(
    base_url=settings.LLM_BASE_URL,
    api_key=settings.LLM_API_KEY,
)

def clean_ai_response(ai_response):
    """
    Corrects the keys in the AI response to match the expected format,
    handles missing or extra keys, and ensures correct data types.
    This function normalizes keys to lowercase.
    """
    # Create a new dictionary with lowercase keys
    normalized_response = {key.lower(): value for key, value in ai_response.items()}

    # Corrected response dictionary
    corrected_response = {}

    # Ensure the score is a float
    if 'score' in normalized_response:
        try:
            corrected_response['score'] = float(normalized_response['score'])
        except ValueError:
            corrected_response['score'] = 0.0  # Default value if conversion fails
    else:
        corrected_response['score'] = 0.0  # Default value if missing

    # Correct capitalization and key names for 'strengths'
    corrected_response['strengths'] = normalized_response.get('strengths', [])

    # Handle 'improvement' vs 'improvements'
    corrected_response['improvements'] = normalized_response.get('improvement', normalized_response.get('improvements', []))

    # Remove any unexpected keys (to make sure only valid keys are included)
    valid_keys = ['score', 'strengths', 'improvements']
    for key in list(normalized_response.keys()):
        if key not in valid_keys:
            normalized_response.pop(key)
    return corrected_response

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
            response = client.chat.completions.create(
                extra_headers={
                    "HTTP-Referer": settings.SITE_URL,  # Optional
                    "X-Title": settings.SITE_NAME,  # Optional
                },
                extra_body={},
                model=settings.LLM_MODEL,
                messages=[{"role": "user", "content": prompt}],
            )

            try:
                response_content =  response.choices[0].message.content
            except Exception as e:
                print(f"Error occured getting content: ", e)
                raise ValidationError(response)
            
            cleaned_content = response_content.strip("```json\n").strip("```")
            print("cleaned content: ", cleaned_content)
            return clean_ai_response(json.loads(cleaned_content))
        except json.JSONDecodeError as e:
            raise ValidationError(f"Invalid JSON response: {e}")
        except Exception as e:
            print(f"Error analyzing resume: {e}")
            raise Exception(f"Error analyzing resume: {e}")

    def compare_multiple_resumes(self, resumes_data, job_description):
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
