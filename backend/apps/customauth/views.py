from rest_framework_simplejwt.views import (
    TokenObtainPairView, 
    TokenRefreshView, 
    TokenVerifyView
)
from .helpers import (
    set_cookie_to_reponse, 
    get_cookie_from_request, 
    clear_cookie_response
)
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from drf_spectacular.utils import extend_schema
from .serializers import CustomTokenObtainPairSerializer
from djoser.social.views import ProviderAuthView
from .comments import (
    token_obtain_class_documentation,
    token_obtain_pair_post_documentation,
    token_refresh_class_documentation,
    token_refresh_post_documentation,
    token_verify_class_documentation,
    token_verify_post_documentation,
    logout_documentation,
    social_auth_documentation,
    social_auth_post_method_documentation,
)
from rest_framework.exceptions import NotFound
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import get_user_model

User = get_user_model()
##############################################################################################



"""
1. Responsible for handling social authentication.
"""
@extend_schema(tags=["Social Authentication"], description=social_auth_documentation)
class CustomProviderAuthView(ProviderAuthView):

    @extend_schema(description=social_auth_post_method_documentation)
    def post(self, request, *args, **kwargs):
        response = super().post(request, *args, **kwargs)

        if response.status_code == 201:
            user_email = response.data.get("user")
            if user_email:
                try:
                    user = User.objects.get(email=user_email)

                    # Create a new refresh token for the user
                    refresh = RefreshToken.for_user(user)
                    refresh['is_admin'] = user.is_admin()
                    refresh['email'] = user.email
                    access_token = str(refresh.access_token)
                    refresh_token = str(refresh)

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

                except User.DoesNotExist:
                    raise NotFound('Authenticated user not found.')
        return response
    


"""
2. Responsible for creating JWT tokens and set in Cookies.
"""
@extend_schema(tags=["Authentication"], description=token_obtain_class_documentation)
class CustomTokenObtainPairView(TokenObtainPairView):
    serializer_class = CustomTokenObtainPairSerializer

    @extend_schema(description=token_obtain_pair_post_documentation)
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
@extend_schema(tags=["Authentication"], description=token_refresh_class_documentation)
class CustomTokenRefreshView(TokenRefreshView):
    @extend_schema(description=token_refresh_post_documentation)
    def post(self, request, *args, **kwargs):
        refresh_token = get_cookie_from_request(request, 'refresh')
        if refresh_token:
            # Create a mutable copy of request.data
            mutable_data = request.data.copy()
            mutable_data['refresh'] = refresh_token
            request._full_data = mutable_data
        
        response = super().post(request, *args, **kwargs)

        print("response: ", response.data)
        print("request user: ", request.user)

        if response.status_code == 200:
            new_access_token = response.data.get('access')
            new_refresh_token = response.data.get('refresh')            
            set_cookie_to_reponse(response, 'access', new_access_token) # set the access cookie in the response            
            set_cookie_to_reponse(response, 'refresh', new_refresh_token) # set the refresh cookie in the response
        
        # return response
        return response



"""
4. Responsible for verifying JWT tokens.
"""
@extend_schema(tags=["Authentication"], description=token_verify_class_documentation)
class CustomTokenVerifyView(TokenVerifyView):
    @extend_schema(description=token_verify_post_documentation)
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
@extend_schema(tags=["Authentication"])
class LogoutView(APIView):
    @extend_schema(description=logout_documentation)
    def post(self, request, *args, **kwargs):
        response = Response(status=status.HTTP_204_NO_CONTENT)
        clear_cookie_response(response, 'access')
        clear_cookie_response(response, 'refresh')
        
        # return response
        return response
        

