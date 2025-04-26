from rest_framework.response import Response
from rest_framework import status
##############################################################################################

class ApiResponse:
    @staticmethod
    def success(message=None, data=None, status_code=status.HTTP_200_OK):
        return Response({
            "success": True,
            "message": message,
            "data": data,
        }, status=status_code)

    @staticmethod
    def error(error=None, data=None, status_code=status.HTTP_500_INTERNAL_SERVER_ERROR):
        return Response({
            "success": False,
            "error": error,
            "data": data,
        }, status=status_code)
