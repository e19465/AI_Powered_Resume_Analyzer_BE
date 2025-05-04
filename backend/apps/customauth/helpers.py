from django.conf import settings
from datetime import datetime, timedelta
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
