import uuid
from rest_framework.views import APIView
from django.contrib.auth import get_user_model
from utils.api_response import ApiResponse
from rest_framework import status
from .models import NewsLetter
from utils.custom_exceptions import (
    BadRequest,
    SomethingWentWrong
)
from .serializers import (
    NewsLetterSerializer,
    ValidateEmailSerializer
)
from rest_framework.exceptions import (
    NotFound, 
    PermissionDenied
)
from .schemas import (
    news_letter_unsubscribe_class,
    news_letter_unsubscribe_delete,
    news_letter_send_subscribe_link_class,
    news_letter_send_subscribe_link_post,
    news_letter_subscribe_class,
    news_letter_subscribe_post,
    news_letter_get_all_class,
    news_letter_get_all_get,
    news_letter_send_unsubscribe_link_class,
    news_letter_send_unsubscribe_link_post
)
from django.conf import settings
from rest_framework.permissions import AllowAny
from datetime import datetime
from urllib.parse import urlencode
from utils.shared import send_email
from utils.constants import (
    NEWSLETTER_SUBSCRIBE_TEMPLATE, 
    NEWSLETTER_UNSUBSCRIBE_TEMPLATE  
)

User = get_user_model()
##############################################################################################



"""
1. API to send the newsletter subscribe link to the user
"""
@news_letter_send_subscribe_link_class
class NewsLetterSendSubscribeLinkView(APIView):
    permission_classes = [AllowAny]

    @news_letter_send_subscribe_link_post
    def post(self, request, *args, **kwargs):
        
        try:
            # get user email from request   
            email = request.data.get("email")
            if not email:
                raise BadRequest("Email is required")
            
            # check for valid email
            serializer = ValidateEmailSerializer(data={"email": email})
            if not serializer.is_valid():
                raise BadRequest("Invalid email")
            
            news_letter_token = uuid.uuid4()
            
            # reset link
            subscribe_url = settings.EMAIL_DOMAIN + f"/newsletter/subscribe/{news_letter_token}?{urlencode({'email': email})}"

            # existing news letter
            existing_news_letter = NewsLetter.objects.filter(email=email).first()
            if existing_news_letter:
                if existing_news_letter.is_email_verified:
                    return ApiResponse.success(
                        message="You are already subscribed to the newsletter",
                        status_code=status.HTTP_200_OK
                    )
                else:
                    existing_news_letter.token = news_letter_token
                    existing_news_letter.save()
            else:
                NewsLetter.objects.create(email=email, token=news_letter_token)

            # send email to user with the link to subscribe
            # Use the custom HTML template
            context = {
                "subscribe_url": subscribe_url,
                "year": datetime.now().year
            }
            subject = "Subscribe to Our Newsletter"

            send_email(subject, context, NEWSLETTER_SUBSCRIBE_TEMPLATE, [email])
            
            return ApiResponse.success(
                message="Newsletter subscription email sent successfully",
                status_code=status.HTTP_200_OK
            )
        except BadRequest as e:
            print("Error in BadRequest", e)
            raise e
        except Exception as e:
            print("Error in sending newsletter subscription email", e)
            raise SomethingWentWrong(f"Something went wrong while sending newsletter subscription email")




"""
2. API to subscribe to the newsletter
"""
@news_letter_subscribe_class
class NewsLetterSubscribeView(APIView):
    permission_classes = [AllowAny]

    @news_letter_subscribe_post
    def post(self, request, *args, **kwargs):
        try:
            # get user email from request   
            email = request.data.get("email")
            token = request.data.get("token")

            if not email or not token:
                raise BadRequest("Email and token are required")
            
            try:
                token = uuid.UUID(token)
            except Exception as e:
                raise BadRequest("Invalid token")
            
            found_for_email = NewsLetter.objects.filter(email=email).first()

            if not found_for_email:
                raise BadRequest("You are not subscribed to the newsletter")

            if found_for_email.is_email_verified:
                return ApiResponse.success(
                    message="You are already subscribed to the newsletter",
                    status_code=status.HTTP_200_OK
                )
            
            if found_for_email.token == token:
                found_for_email.is_email_verified = True
                found_for_email.save()
            else:
                raise BadRequest("Invalid token")
            
            return ApiResponse.success(
                message="Newsletter subscription completed!",
                status_code=status.HTTP_200_OK
            )
        except BadRequest as e:
            raise e
        except Exception as e:
            print(f"[Newsletter Subscribe Error] : {e}")
            raise SomethingWentWrong(f"Something went wrong while subscribing to newsletter")
      
    

"""
3. API to get all newsletter subscriptions
"""
@news_letter_get_all_class
class NewsLetterGetAllView(APIView):

    @news_letter_get_all_get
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
            print(f"[Newsletter Get All Error] : {e}")
            raise SomethingWentWrong(f"Something went wrong while fetching all newsletter subscriptions")



"""
4. API to send the newsletter unsubscribe link to the user
"""
@news_letter_send_unsubscribe_link_class
class NewsLetterSendUnsubscribeLinkView(APIView):
    permission_classes = [AllowAny]

    @news_letter_send_unsubscribe_link_post
    def post(self, request, *args, **kwargs):
        try:
            # get user email from request
            email = request.data.get("email")
            if not email:
                raise BadRequest("Email is required")
            
            # check for valid email
            serializer = ValidateEmailSerializer(data={"email": email})
            if not serializer.is_valid():
                raise BadRequest("Invalid email")
            
            # get news letter
            news_letter = NewsLetter.objects.get(email=email)
            
            # reset link
            unsubscribe_url = settings.EMAIL_DOMAIN + f"/newsletter/unsubscribe/{news_letter.token}"
            
            # send email to user with the link to unsubscribe
            # Use the custom HTML template
            context = {
                "unsubscribe_url": unsubscribe_url,
                "year": datetime.now().year
            }
            subject = "Unsubscribe from Our Newsletter"

            send_email(subject, context, NEWSLETTER_UNSUBSCRIBE_TEMPLATE, [email])

            return ApiResponse.success(
                message="Newsletter unsubscribe link sent successfully",
                status_code=status.HTTP_200_OK
            )
        except NewsLetter.DoesNotExist:
            raise NotFound("Newsletter subscription not found")
        except BadRequest as e:
            raise e
        except Exception as e:
            print(f"[Newsletter Send Unsubscribe Link Error] : {e}")
            raise SomethingWentWrong(f"Something went wrong while sending newsletter unsubscribe link")
        


"""
5. API to unsubscribe from the newsletter
"""
@news_letter_unsubscribe_class
class NewsLetterUnsubscribeView(APIView):
    permission_classes = [AllowAny]

    @news_letter_unsubscribe_delete
    def delete(self, request, *args, **kwargs):
        try:
            # get user email from request
            token = kwargs.get("token")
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
        except NewsLetter.DoesNotExist:
            raise NotFound("Newsletter subscription not found")
        except PermissionDenied as e:
            raise e
        except Exception as e:
            print(f"[Newsletter Unsubscribe Error] : {e}")
            raise SomethingWentWrong(f"Something went wrong while unsubscribing from newsletter")
