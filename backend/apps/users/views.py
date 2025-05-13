from djoser.views import UserViewSet
from rest_framework.decorators import action
from django.contrib.auth import get_user_model
from .schemas import (
    user_viewset_class,
    user_viewset_me,
    user_viewset_activation,
    user_viewset_resend_activation,
    user_viewset_set_password,
    user_viewset_reset_password,
    user_viewset_reset_password_confirm,
    user_viewset_set_username,
    user_viewset_reset_username,
    user_viewset_reset_username_confirm,
)
from utils.api_response import ApiResponse
from rest_framework import status

User = get_user_model()
##############################################################################################


@user_viewset_class
class CustomUserViewSet(UserViewSet):
    
    @user_viewset_me
    @action(["get", "put", "patch", "delete"], detail=False)
    def me(self, request, *args, **kwargs):
        response =  super().me(request, *args, **kwargs)
       
        # return response
        return ApiResponse.success(
            message="User details fetched successfully",
            data=response.data,
            status_code=response.status_code if response.status_code == 200 else status.HTTP_200_OK
        )

    @user_viewset_activation
    @action(["post"], detail=False)
    def activation(self, request, *args, **kwargs):
        response = super().activation(request, *args, **kwargs)

        # return response
        return ApiResponse.success(
            message="User activation successful",
            data=response.data,
            status_code=response.status_code if response.status_code == 200 else status.HTTP_200_OK
        )

    @user_viewset_resend_activation
    @action(["post"], detail=False)
    def resend_activation(self, request, *args, **kwargs):
        response = super().resend_activation(request, *args, **kwargs)

        # return response
        return ApiResponse.success(
            message="User activation resend successful",
            data=response.data,
            status_code=response.status_code if response.status_code == 200 else status.HTTP_200_OK
        )

    @user_viewset_set_password
    @action(["post"], detail=False)
    def set_password(self, request, *args, **kwargs):
        response = super().set_password(request, *args, **kwargs)

        # return response
        return ApiResponse.success(
            message="User password set successfully",
            data=response.data,
            status_code=response.status_code if response.status_code == 200 else status.HTTP_200_OK
        )

    @user_viewset_reset_password
    @action(["post"], detail=False)
    def reset_password(self, request, *args, **kwargs):
        response = super().reset_password(request, *args, **kwargs)

        # return response
        return ApiResponse.success(
            message="User password reset successful",
            data=response.data,
            status_code=response.status_code if response.status_code == 200 else status.HTTP_200_OK
        )

    @user_viewset_reset_password_confirm
    @action(["post"], detail=False)
    def reset_password_confirm(self, request, *args, **kwargs):
        response = super().reset_password_confirm(request, *args, **kwargs)

        # return response
        return ApiResponse.success(
            message="User password reset confirmation successful",
            data=response.data,
            status_code=response.status_code if response.status_code == 200 else status.HTTP_200_OK
        )

    @user_viewset_set_username
    @action(["post"], detail=False, url_path=f"set_{User.USERNAME_FIELD}")
    def set_username(self, request, *args, **kwargs):
        response = super().set_username(request, *args, **kwargs)

        # return response
        return ApiResponse.success(
            message="User username set successfully",
            data=response.data,
            status_code=response.status_code if response.status_code == 200 else status.HTTP_200_OK
        )

    @user_viewset_reset_username
    @action(["post"], detail=False, url_path=f"reset_{User.USERNAME_FIELD}")
    def reset_username(self, request, *args, **kwargs):
        response = super().reset_username(request, *args, **kwargs)

        # return response
        return ApiResponse.success(
            message="User username reset successful",
            data=response.data,
            status_code=response.status_code if response.status_code == 200 else status.HTTP_200_OK
        )

    @user_viewset_reset_username_confirm
    @action(["post"], detail=False, url_path=f"reset_{User.USERNAME_FIELD}_confirm")
    def reset_username_confirm(self, request, *args, **kwargs):
        response = super().reset_username_confirm(request, *args, **kwargs)

        # return response
        return ApiResponse.success(
            message="User username reset confirmation successful",
            data=response.data,
            status_code=response.status_code if response.status_code == 200 else status.HTTP_200_OK
        )



