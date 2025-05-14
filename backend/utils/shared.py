import os
import uuid
from django.core.mail import send_mail
from django.template.loader import render_to_string
from django.utils.html import strip_tags
from openai import OpenAI
from django.conf import settings
from .aws import upload_to_aws, delete_multiple_files_from_aws
from .constants import RESUME_FOLDER
##############################################################################################

# Initialize the OpenAI client
client = OpenAI(
    base_url=settings.LLM_BASE_URL,
    api_key=settings.LLM_API_KEY,
)

##############################################################################################


"""
1. Sends an email to the recipient list
"""
def send_email(subject, context, template, recipient_list):
    """
    Sends an email to the recipient list
    Args:
        subject: The subject of the email
        context: The context of the email
        template: The template of the email
        recipient_list: The recipient list of the email
    """

    try:
        html_message = render_to_string(template, context)
        plain_message = strip_tags(html_message)
        from_email = settings.DEFAULT_FROM_EMAIL

        send_mail(
            subject=subject,
            message=plain_message,
            from_email=from_email,
            recipient_list=recipient_list,
            html_message=html_message
        )
    except Exception as e:
        raise e




"""
2. Gets the AI response from the OpenAI client
"""
def get_ai_response(prompt):
    """
    Gets the AI response from the OpenAI client
    Args:
        prompt: The prompt to send to the OpenAI client
    Returns:
        The AI response from the OpenAI client
    """
    try:
        response = client.chat.completions.create(
            extra_headers={
                "HTTP-Referer": settings.SITE_URL,  # Optional
                "X-Title": settings.SITE_NAME,  # Optional
            },
            extra_body={},
            model=settings.LLM_MODEL,
            messages=[{"role": "user", "content": prompt}],
        )
        return response.choices[0].message.content
    except Exception as e:
        raise e




"""
3. Uploads a file to AWS S3 and returns the URL
"""
def upload_file_to_aws_return_url(file, user_id):
    """
    Uploads a file to AWS S3 and returns the URL
    Args:
        file: The file to upload to AWS S3
        user_id: The user ID of the file
    Returns:
        The URL of the uploaded file
    """
    try:
        file_extension = os.path.splitext(file.name)[1]
        unique_filename = f"{user_id}_{uuid.uuid4()}{file_extension}"
        uploaded_url = upload_to_aws(file, unique_filename, RESUME_FOLDER)
        return uploaded_url
    except Exception as e:
        raise e



"""
4. Deletes multiple files from AWS S3
"""
def delete_files_from_aws(file_urls):
    """
    Deletes multiple files from AWS S3
    Args:
        file_urls: The URLs list of the files to delete from AWS S3
    """
    try:
        delete_multiple_files_from_aws(file_urls)
    except Exception as e:
        raise e

