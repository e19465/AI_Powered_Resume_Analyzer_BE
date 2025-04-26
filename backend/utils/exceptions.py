from rest_framework.views import exception_handler
from rest_framework.response import Response
from rest_framework import status
from rest_framework.exceptions import AuthenticationFailed, NotAuthenticated, PermissionDenied
from utils.api_response import ApiResponse
##############################################################################################

def custom_exception_handler(exc, context):
    """
    Custom exception handler that overrides the default DRF behavior.

    This function intercepts exceptions raised during request processing,
    and ensures that all error responses follow a consistent structure:
    {
        "error": "<error message>",
        "status": <status_code>
    }

    Args:
        exc (Exception): The exception raised.
        context (dict): Additional context about the exception (e.g., the request).

    Returns:
        Response: A DRF Response object with a consistent error format.
    """
    
    # Call DRF's default exception handler first
    response = exception_handler(exc, context)

    # Logging for debug
    print("=============================================")
    print("Exception: ", exc)
    print("Type: ", type(exc))
    print("Response: ", response)
    print("=============================================")

    # Handle Authentication errors specifically
    if isinstance(exc, NotAuthenticated):
        # Token not provided or invalid response
        return ApiResponse.error(
            error="Authentication credentials were not provided.",
            data=None,
            status_code=status.HTTP_401_UNAUTHORIZED
        )

    elif isinstance(exc, AuthenticationFailed):
        # Token provided but invalid or expired
        return ApiResponse.error(
            error=str(exc) or "Invalid or expired token.",
            data=None,
            status_code=status.HTTP_403_FORBIDDEN
        )

    elif isinstance(exc, PermissionDenied):
        # User does not have permission to perform the action
        return ApiResponse.error(
            error=str(exc) or "You do not have permission to perform this action.",
            data=None,
            status_code=status.HTTP_403_FORBIDDEN
        )

    if response is not None:
        # Consolidate DRF error messages into a single string
        if isinstance(response.data, dict):
            error_messages = []

            for field, messages in response.data.items():
                if isinstance(messages, list):
                    error_messages.extend(messages)
                else:
                    error_messages.append(str(messages))

            error_message = " ".join(error_messages)
        else:
            error_message = str(response.data)

        # Consolidate DRF error messages into a single string
        return ApiResponse.error(
            error=error_message,
            data=None,
            status_code=response.status_code
        )

    # Catch-all fallback
    return ApiResponse.error(
        error="Something went wrong",
        data=None,
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR
    )
