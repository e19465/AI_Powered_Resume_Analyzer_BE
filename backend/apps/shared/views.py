from rest_framework.views import APIView
from rest_framework import status
from drf_spectacular.utils import extend_schema
from utils.api_response import ApiResponse
from utils.custom_exceptions import BadRequest
from django.core.mail import send_mail
from rest_framework.exceptions import ValidationError
from django.conf import settings
from rest_framework.permissions import AllowAny
from django.core.mail import send_mail
from django.template.loader import render_to_string
from django.utils.html import strip_tags
from datetime import datetime
from .comments import (
    SendContactEmailView_class_documentation,
    SendContactEmailView_post_documentation
)
##############################################################################################



@extend_schema(tags=["Shared"], description=SendContactEmailView_class_documentation)
class SendContactEmailView(APIView):
    permission_classes = [AllowAny]
    
    @extend_schema(description=SendContactEmailView_post_documentation)
    def post(self, request, *args, **kwargs):
        
        try:
            email = request.data.get("email")
            reason = request.data.get("reason")
            description = request.data.get("description")

            if not email or not reason or not description:
                raise BadRequest("All fields are required (email, reason, description)")

            context = {
                "email": email,
                "reason": reason,
                "description": description,
                "year": datetime.now().year
            }
            subject = "New Contact Request from Resume Analyzer Application"
            html_message = render_to_string("emails/contact_me.html", context)
            plain_message = strip_tags(html_message)
            from_email = settings.DEFAULT_FROM_EMAIL
            recipient_list = [settings.DEFAULT_FROM_EMAIL]

            send_mail(
                subject=subject,
                message=plain_message,
                from_email=from_email,
                recipient_list=recipient_list,
                html_message=html_message
            )

            return ApiResponse.success(
                message="Email sent successfully",
                status_code=status.HTTP_200_OK
            )
            
        except BadRequest as e:
            raise e
        except Exception as e:
            raise ValidationError(str(e))