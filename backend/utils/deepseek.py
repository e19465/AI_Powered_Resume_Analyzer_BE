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
        Analyze this resume against the job description and provide:
        1. Matching score out of 10
        2. Key strengths
        3. Improvement suggestions
        
        Resume:
        {resume_text}
        
        Job Description:
        {job_description}
        
        Respond in this JSON format:
        {{
            "score": float,
            "strengths": list[str],
            "improvements": list[str]
        }}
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
            return json.loads(cleaned_content)
        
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
