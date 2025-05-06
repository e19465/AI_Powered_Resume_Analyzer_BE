from django.conf import settings
from django.contrib.auth import get_user_model
import jwt
from rest_framework.exceptions import AuthenticationFailed
from rest_framework_simplejwt.tokens import RefreshToken

User = get_user_model()
##############################################################################################

"""
1. Set cookies in the response for access and refresh tokens.
"""
def set_cookie_to_reponse(response, type, token):
    data_key = 'AUTH_ACCESS_COOKIE_NAME' if type == 'access' else 'AUTH_REFRESH_COOKIE_NAME'
    lifetime_key = 'AUTH_ACCESS_COOKIE_LIFETIME' if type == 'access' else 'AUTH_REFRESH_COOKIE_LIFETIME'

    response.set_cookie(
        key=settings.SIMPLE_JWT[data_key],
        value=token,
        httponly=settings.SIMPLE_JWT['AUTH_COOKIE_HTTP_ONLY'],
        samesite=settings.SIMPLE_JWT['AUTH_COOKIE_SAMESITE'],
        secure=True,
        path=settings.SIMPLE_JWT['AUTH_COOKIE_PATH'],
        max_age=settings.SIMPLE_JWT[lifetime_key]
    )


"""
2. Get the cookie from the request for access and refresh tokens.
"""
def get_cookie_from_request(request, type):
    data_key = 'AUTH_ACCESS_COOKIE_NAME' if type == 'access' else 'AUTH_REFRESH_COOKIE_NAME'
    return request.COOKIES.get(settings.SIMPLE_JWT[data_key])


"""
3. Clear the cookie from the response for access and refresh tokens.
"""
def clear_cookie_response(response, type):
    data_key = 'AUTH_ACCESS_COOKIE_NAME' if type == 'access' else 'AUTH_REFRESH_COOKIE_NAME'
    response.delete_cookie(
        key=settings.SIMPLE_JWT[data_key],
        path=settings.SIMPLE_JWT['AUTH_COOKIE_PATH'],
    )


"""
4. Get the user from the access token.
"""
def get_user_from_access_token(access_token):
    try:
        decoded_access_token = jwt.decode(access_token, settings.SECRET_KEY, algorithms=['HS256'])
        user_id = decoded_access_token.get('user_id')
        user = User.objects.get(id=user_id)
        return user
    except jwt.ExpiredSignatureError:
        raise AuthenticationFailed('Access token has expired.')
    except jwt.InvalidTokenError:
        raise AuthenticationFailed('Invalid access token.')


"""
5. Obtain new tokens for the user.
"""
def obtain_new_tokens(user):
    try:

        # check user is instance of User model
        if not isinstance(user, User):
            raise AuthenticationFailed('Invalid user')

        refresh = RefreshToken.for_user(user)
        refresh['is_admin'] = user.is_admin()
        refresh['email'] = user.email
        return {
            "access": str(refresh.access_token),
            "refresh": str(refresh)
        }
    
    except AuthenticationFailed as e:
        raise e
    except Exception as e:
        raise AuthenticationFailed('Failed to obtain new tokens.')
    
