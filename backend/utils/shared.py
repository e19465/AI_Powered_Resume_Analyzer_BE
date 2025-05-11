from django.core.mail import send_mail
from django.template.loader import render_to_string
from django.utils.html import strip_tags
from openai import OpenAI
from django.conf import settings
##############################################################################################

# Initialize the OpenAI client
client = OpenAI(
    base_url=settings.LLM_BASE_URL,
    api_key=settings.LLM_API_KEY,
)

##############################################################################################

def send_email(subject, context, template, recipient_list):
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

def get_ai_response(prompt):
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
