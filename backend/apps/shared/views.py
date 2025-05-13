from rest_framework.views import APIView
from rest_framework import status
from utils.api_response import ApiResponse
from utils.custom_exceptions import (
    BadRequest,
    SomethingWentWrong
)
from django.conf import settings
from rest_framework.permissions import AllowAny
from datetime import datetime
from utils.shared import send_email
from utils.constants import CONTACT_ME_TEMPLATE
from .schemas import (
    send_contact_email_class,
    send_contact_email_post
)
##############################################################################################



"""
1. API to send the contact email
"""
@send_contact_email_class
class SendContactEmailView(APIView):
    permission_classes = [AllowAny]
    
    @send_contact_email_post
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

            send_email(subject, context, CONTACT_ME_TEMPLATE, [settings.DEFAULT_FROM_EMAIL])
            
            return ApiResponse.success(
                message="Email sent successfully",
                status_code=status.HTTP_200_OK
            )
            
        except BadRequest as e:
            raise e
        except Exception as e:
            print(f"[Send Contact Email Error] : {e}")
            raise SomethingWentWrong("Something went wrong while sending contact email")