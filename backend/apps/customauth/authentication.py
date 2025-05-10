from rest_framework_simplejwt.authentication import JWTAuthentication
from drf_spectacular.extensions import OpenApiAuthenticationExtension
from django.conf import settings
##############################################################################################

class CustomJWTAuthentication(JWTAuthentication):
    """
    Custom JWT authentication class that extends the default JWTAuthentication
    to allow retrieving the token from HTTP-only cookies if no Authorization
    header is present in the request.

    This is particularly useful for frontends using cookies instead of localStorage
    to store access tokens (for better security against XSS attacks).
    """

    def authenticate(self, request):
        """
        Authenticates the user by extracting the JWT token from either the Authorization
        header or a secure cookie, then validating and decoding it to retrieve the user.

        Parameters:
            request (HttpRequest): The incoming HTTP request.

        Returns:
            A tuple of (user, validated_token) if authentication succeeds, or None if it fails.
        """
        try:
            # Attempt to extract the JWT from the Authorization header
            header = self.get_header(request)

            if header is None:
                # If no Authorization header is found, try to get the token from the cookie
                raw_token = request.COOKIES.get(settings.SIMPLE_JWT["AUTH_ACCESS_COOKIE_NAME"]) or None
            else:
                # If header exists, extract the raw token from it
                raw_token = self.get_raw_token(header)

            # If no token was found in either header or cookies, return None (unauthenticated)
            if raw_token is None:
                return None

            # Validate the token
            validated_token = self.get_validated_token(raw_token)

            # Return the user associated with the validated token and the token itself
            return self.get_user(validated_token), validated_token

        except Exception:
            # If any error occurs (invalid token, etc.), fail silently and return None
            return None
        


class CustomJWTAuthenticationScheme(OpenApiAuthenticationExtension):
    target_class = 'customauth.authentication.CustomJWTAuthentication'  # dotted import path
    name = 'CustomJWTAuth'

    def get_security_definition(self, auto_schema):
        return {
            'type': 'http',
            'scheme': 'bearer',
            'bearerFormat': 'JWT'
        }