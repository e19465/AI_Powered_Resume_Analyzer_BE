import jwt
from rest_framework_simplejwt.views import (
    TokenObtainPairView, 
    TokenRefreshView, 
    TokenVerifyView
)
from .helpers import (
    set_cookie_to_reponse, 
    get_cookie_from_request, 
    clear_cookie_response,
    obtain_new_tokens
)
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializers import CustomTokenObtainPairSerializer
from djoser.social.views import ProviderAuthView
from .schemas import (
    logout_class,
    logout_post,
    custom_provider_auth_class,
    custom_provider_auth_get,
    custom_provider_auth_post,
    custom_token_obtain_pair_class,
    custom_token_obtain_pair_post,
    custom_token_refresh_class,
    custom_token_refresh_post,
    custom_token_verify_class,
    custom_token_verify_post,
)
from rest_framework.exceptions import (
    NotFound, 
    AuthenticationFailed
)
from django.contrib.auth import get_user_model
from django.conf import settings

User = get_user_model()
##############################################################################################



"""
1. Responsible for handling social authentication.
"""
@custom_provider_auth_class
class CustomProviderAuthView(ProviderAuthView):

    @custom_provider_auth_get
    def get(self, request, *args, **kwargs):
        return super().get(request, *args, **kwargs)

    @custom_provider_auth_post
    def post(self, request, *args, **kwargs):
        response = super().post(request, *args, **kwargs)

        if response.status_code == 201:
            user_email = response.data.get("user")
            if user_email:
                try:
                    user = User.objects.get(email=user_email)

                    # Create a new refresh token for the user
                    tokens = obtain_new_tokens(user)
                    access_token = tokens.get('access')
                    refresh_token = tokens.get('refresh')

                    if not access_token or not refresh_token:
                        raise AuthenticationFailed('Failed to obtain new tokens.')

                    response.data.pop('user', None)  # Remove the user field from the response data
                    response.data.pop('access', None)  # Remove the access field from the response data
                    response.data.pop('refresh', None)  # Remove the refresh field from the response data

                    # Set the new tokens in the response data
                    response.data['access'] = access_token
                    response.data['refresh'] = refresh_token
                    response.data['is_admin'] = user.is_admin()
                    response.data['email'] = user.email

                    # Set the tokens in cookies
                    set_cookie_to_reponse(response, 'access', access_token)
                    set_cookie_to_reponse(response, 'refresh', refresh_token)
                
                except AuthenticationFailed as e:
                    raise e
                except User.DoesNotExist:
                    raise NotFound('Authenticated user not found.')
        return response
    


"""
2. Responsible for creating JWT tokens and set in Cookies.
"""
@custom_token_obtain_pair_class
class CustomTokenObtainPairView(TokenObtainPairView):
    serializer_class = CustomTokenObtainPairSerializer

    @custom_token_obtain_pair_post
    def post(self, request, *args, **kwargs):
        response = super().post(request, *args, **kwargs)
        
        if response.status_code == 200:
            access_token = response.data.get('access')
            refresh_token = response.data.get('refresh')
            set_cookie_to_reponse(response, 'access', access_token) # set the access cookie in the response            
            set_cookie_to_reponse(response, 'refresh', refresh_token) # set the refresh cookie in the response

        # return response
        return response



"""
3. Responsible for refreshing JWT tokens and set new tokens in Cookies.
"""
@custom_token_refresh_class
class CustomTokenRefreshView(TokenRefreshView):
    @custom_token_refresh_post
    def post(self, request, *args, **kwargs):
        refresh_token = get_cookie_from_request(request, 'refresh')
        if refresh_token:
            # Create a mutable copy of request.data
            mutable_data = request.data.copy()
            mutable_data['refresh'] = refresh_token
            request._full_data = mutable_data
        
        # Get the response from the parent class
        response = super().post(request, *args, **kwargs)

        if response.status_code == 200:
            obtained_access_token = response.data.get('access') 
            decoded_access_token = jwt.decode(obtained_access_token, settings.SECRET_KEY, algorithms=['HS256'])
            user_id = decoded_access_token.get('user_id')
            if user_id:
                try:
                    user = User.objects.get(id=user_id)

                    # Create a new access and refresh token for the user
                    tokens = obtain_new_tokens(user)
                    new_access_token = tokens.get('access')
                    new_refresh_token = tokens.get('refresh')

                    if not new_access_token or not new_refresh_token:
                        raise AuthenticationFailed('Failed to obtain new tokens.')

                    response.data.pop('access', None)  # Remove the access field from the response data
                    response.data.pop('refresh', None)  # Remove the refresh field from the response data

                    response.data['access'] = new_access_token
                    response.data['refresh'] = new_refresh_token

                    set_cookie_to_reponse(response, 'access', new_access_token) # set the access cookie in the response            
                    set_cookie_to_reponse(response, 'refresh', new_refresh_token) # set the refresh cookie in the response

                except AuthenticationFailed as e:
                    raise e
                except User.DoesNotExist:
                    raise AuthenticationFailed('Invalid access token.')
            else:
                raise AuthenticationFailed('Invalid access token.')
        
        # return response
        return response



"""
4. Responsible for verifying JWT tokens.
"""
@custom_token_verify_class
class CustomTokenVerifyView(TokenVerifyView):

    @custom_token_verify_post
    def post(self, request, *args, **kwargs):
        access_token = get_cookie_from_request(request, 'access')
        if access_token:
            request.data['token'] = access_token
        response = super().post(request, *args, **kwargs)

        # return response
        return response



"""
5. Responsible for logging out the user by clearing the JWT tokens from cookies.
"""
@logout_class
class LogoutView(APIView):

    @logout_post
    def post(self, request, *args, **kwargs):
        response = Response(status=status.HTTP_204_NO_CONTENT)
        clear_cookie_response(response, 'access')
        clear_cookie_response(response, 'refresh')
        
        # return response
        return response
        

