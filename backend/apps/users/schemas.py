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
from utils.api_response_serializer import ApiResponseSerializer
from drf_spectacular.utils import extend_schema, OpenApiParameter
from drf_spectacular.types import OpenApiTypes
##############################################################################################



#! Analyze Resume
user_viewset_class = extend_schema(
    tags=["User-Account"],
    responses=ApiResponseSerializer,
    description=viewset_documentation,
)

user_viewset_me = extend_schema(
    description=me_documentation,
)

user_viewset_activation = extend_schema(
    description=activation_documentation,
)

user_viewset_resend_activation = extend_schema(
    description=resend_activation_documentation,
)

user_viewset_set_password = extend_schema(
    description=set_password_documentation,
)

user_viewset_reset_password = extend_schema(
    description=reset_password_documentation,
)

user_viewset_reset_password_confirm = extend_schema(
    description=reset_password_confirm_documentation,
)

user_viewset_set_username = extend_schema(
    description=set_username_documentation,
)

user_viewset_reset_username = extend_schema(
    description=reset_username_documentation,
)

user_viewset_reset_username_confirm = extend_schema(
    description=reset_username_confirm_documentation,
)


