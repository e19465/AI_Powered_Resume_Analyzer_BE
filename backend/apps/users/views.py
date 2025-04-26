from djoser.views import UserViewSet
from rest_framework.decorators import action
from drf_spectacular.utils import extend_schema
from django.contrib.auth import get_user_model
from .comments import (
    viewset_documentation,
    me_documentation,
    activation_documentation,
    resend_activation_documentation,
    set_password_documentation,
    reset_password_documentation,
    reset_password_confirm_documentation,
    set_username_documentation,
    reset_username_documentation,
    reset_username_confirm_documentation,
)
from utils.api_response import ApiResponse
from rest_framework import status
##############################################################################################

User = get_user_model()
##############################################################################################

@extend_schema(tags=["User-Account"], description=viewset_documentation)
class CustomUserViewSet(UserViewSet):
    
    @extend_schema(description=me_documentation)
    @action(["get", "put", "patch", "delete"], detail=False)
    def me(self, request, *args, **kwargs):
        response =  super().me(request, *args, **kwargs)
       
        # return response
        return ApiResponse.success(
            message="User details fetched successfully",
            data=response.data,
            status_code=response.status_code if response.status_code == 200 else status.HTTP_200_OK
        )

    @extend_schema(description=activation_documentation)
    @action(["post"], detail=False)
    def activation(self, request, *args, **kwargs):
        response = super().activation(request, *args, **kwargs)

        # return response
        return ApiResponse.success(
            message="User activation successful",
            data=response.data,
            status_code=response.status_code if response.status_code == 200 else status.HTTP_200_OK
        )

    @extend_schema(description=resend_activation_documentation)
    @action(["post"], detail=False)
    def resend_activation(self, request, *args, **kwargs):
        response = super().resend_activation(request, *args, **kwargs)

        # return response
        return ApiResponse.success(
            message="User activation resend successful",
            data=response.data,
            status_code=response.status_code if response.status_code == 200 else status.HTTP_200_OK
        )

    @extend_schema(description=set_password_documentation)
    @action(["post"], detail=False)
    def set_password(self, request, *args, **kwargs):
        response = super().set_password(request, *args, **kwargs)

        # return response
        return ApiResponse.success(
            message="User password set successfully",
            data=response.data,
            status_code=response.status_code if response.status_code == 200 else status.HTTP_200_OK
        )

    @extend_schema(description=reset_password_documentation)
    @action(["post"], detail=False)
    def reset_password(self, request, *args, **kwargs):
        response = super().reset_password(request, *args, **kwargs)

        # return response
        return ApiResponse.success(
            message="User password reset successful",
            data=response.data,
            status_code=response.status_code if response.status_code == 200 else status.HTTP_200_OK
        )

    @extend_schema(description=reset_password_confirm_documentation)
    @action(["post"], detail=False)
    def reset_password_confirm(self, request, *args, **kwargs):
        response = super().reset_password_confirm(request, *args, **kwargs)

        # return response
        return ApiResponse.success(
            message="User password reset confirmation successful",
            data=response.data,
            status_code=response.status_code if response.status_code == 200 else status.HTTP_200_OK
        )

    @extend_schema(description=set_username_documentation)
    @action(["post"], detail=False, url_path=f"set_{User.USERNAME_FIELD}")
    def set_username(self, request, *args, **kwargs):
        response = super().set_username(request, *args, **kwargs)

        # return response
        return ApiResponse.success(
            message="User username set successfully",
            data=response.data,
            status_code=response.status_code if response.status_code == 200 else status.HTTP_200_OK
        )

    @extend_schema(description=reset_username_documentation)
    @action(["post"], detail=False, url_path=f"reset_{User.USERNAME_FIELD}")
    def reset_username(self, request, *args, **kwargs):
        response = super().reset_username(request, *args, **kwargs)

        # return response
        return ApiResponse.success(
            message="User username reset successful",
            data=response.data,
            status_code=response.status_code if response.status_code == 200 else status.HTTP_200_OK
        )

    @extend_schema(description=reset_username_confirm_documentation)    
    @action(["post"], detail=False, url_path=f"reset_{User.USERNAME_FIELD}_confirm")
    def reset_username_confirm(self, request, *args, **kwargs):
        response = super().reset_username_confirm(request, *args, **kwargs)

        # return response
        return ApiResponse.success(
            message="User username reset confirmation successful",
            data=response.data,
            status_code=response.status_code if response.status_code == 200 else status.HTTP_200_OK
        )
