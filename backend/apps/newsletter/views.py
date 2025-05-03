import uuid
from rest_framework.views import APIView
from drf_spectacular.utils import extend_schema
from django.contrib.auth import get_user_model
from utils.api_response import ApiResponse
from rest_framework import status
from .models import NewsLetter
from .serializers import NewsLetterSerializer
from rest_framework.exceptions import ValidationError, NotFound, PermissionDenied
from utils.custom_exceptions import BadRequest
from .comments import (
    NewsLetterSubscribeView_class_documentation,
    NewsLetterSubscribeView_post_documentation,
    NewsLetterGetAllView_class_documentation,
    NewsLetterGetAllView_get_documentation,
    NewsLetterUnsubscribeView_class_documentation,
    NewsLetterUnsubscribeView_delete_documentation
)
from django.conf import settings
from rest_framework.permissions import AllowAny
from django.core.mail import send_mail
from django.template.loader import render_to_string
from django.utils.html import strip_tags
from datetime import datetime

User = get_user_model()
##############################################################################################



"""
1. API to subscribe to the newsletter
"""
@extend_schema(tags=["Newsletter"], description=NewsLetterSubscribeView_class_documentation)
class NewsLetterSubscribeView(APIView):
    permission_classes = [AllowAny]

    @extend_schema(description=NewsLetterSubscribeView_post_documentation)
    def post(self, request, *args, **kwargs):
        
        try:
            # get user email from request   
            email = request.data.get("email")
            if not email:
                raise BadRequest("Email is required")
            
            # check if user is already subscribed to the newsletter
            # if true return success message
            if NewsLetter.objects.filter(email=email).exists():
                return ApiResponse.success(
                    message="You are already subscribed to the newsletter",
                    status_code=status.HTTP_200_OK
                )
            
            # create news letter subscription
            NewsLetter.objects.create(email=email)
            
            return ApiResponse.success(
                message="Newsletter subscribed successfully",
                status_code=status.HTTP_200_OK
            )
        except BadRequest as e:
            raise e
        except Exception as e:
            raise ValidationError(e)
      
    

"""
2. API to get all newsletter subscriptions
"""
@extend_schema(tags=["Newsletter"], description=NewsLetterGetAllView_class_documentation)
class NewsLetterGetAllView(APIView):
    @extend_schema(description=NewsLetterGetAllView_get_documentation)
    def get(self, request, *args, **kwargs):
        try:
            # get user
            user = request.user
            
            # check if user is admin
            if not user.is_admin():
                raise PermissionDenied()
            
            # get all news letters
            news_letter = NewsLetter.objects.all()
            serializer = NewsLetterSerializer(news_letter, many=True)
            return ApiResponse.success(
                message="Newsletter subscriptions fetched successfully",
                data=serializer.data,
                status_code=status.HTTP_200_OK
            )
        except PermissionDenied as e:
            raise e
        except Exception as e:
            raise ValidationError(e)



"""
3. API to send the newsletter unsubscribe link to the user
"""
@extend_schema(tags=["Newsletter"], description="")
class NewsLetterSendUnsubscribeLinkView(APIView):
    permission_classes = [AllowAny]

    @extend_schema(description="")
    def post(self, request, *args, **kwargs):
        try:
            # get user email from request
            email = request.data.get("email")
            if not email:
                raise BadRequest("Email is required")
            
            # get news letter
            news_letter = NewsLetter.objects.get(email=email)
            
            # reset link
            # user_email = news_letter.email
            # TODO: change to user email in production
            user_email = "mydemoproject10@gmail.com"
            unsubscribe_url = settings.EMAIL_DOMAIN + f"/newsletter/unsubscribe/{news_letter.token}"


            
            # send email to user with the link to unsubscribe
            # Use the custom HTML template
            context = {
                "unsubscribe_url": unsubscribe_url,
                "year": datetime.now().year
            }
            subject = "Unsubscribe from Our Newsletter"
            html_message = render_to_string("emails/unsubscribe_newsletter.html", context)
            plain_message = strip_tags(html_message)
            from_email = settings.DEFAULT_FROM_EMAIL
            recipient_list = [user_email]

            send_mail(
                subject=subject,
                message=plain_message,
                from_email=from_email,
                recipient_list=recipient_list,
                html_message=html_message
            )

            return ApiResponse.success(
                message="Newsletter unsubscribe link sent successfully",
                data={"url": unsubscribe_url},
                status_code=status.HTTP_200_OK
            )
        except NewsLetter.DoesNotExist:
            raise NotFound("Newsletter subscription not found")
        except BadRequest as e:
            raise e
        except Exception as e:
            raise ValidationError(e)
        


"""
4. API to unsubscribe from the newsletter
"""
@extend_schema(tags=["Newsletter"], description=NewsLetterUnsubscribeView_class_documentation)
class NewsLetterUnsubscribeView(APIView):
    permission_classes = [AllowAny]

    @extend_schema(description=NewsLetterUnsubscribeView_delete_documentation)
    def delete(self, request, *args, **kwargs):
        try:
            # get user email from request
            token = request.data.get("token")
            if not token:
                raise BadRequest("Token is required")
            
            # validate token
            try:
                token = uuid.UUID(token)
            except Exception as e:
                raise BadRequest("Invalid token")

            # get news letter
            news_letter = NewsLetter.objects.get(token=token)
            
            # delete news letter
            news_letter.delete()
            
            return ApiResponse.success(
                message="Newsletter unsubscribed successfully",
                status_code=status.HTTP_200_OK
            )

        except BadRequest as e:
            raise e
        except User.DoesNotExist:
            raise NotFound("Subscriber not found")
        except NewsLetter.DoesNotExist:
            raise NotFound("Newsletter subscription not found")
        except PermissionDenied as e:
            raise e
        except Exception as e:
            raise ValidationError(e)
