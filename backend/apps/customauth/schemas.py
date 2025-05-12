from drf_spectacular.utils import extend_schema, OpenApiParameter, OpenApiResponse
from drf_spectacular.types import OpenApiTypes
from .comments import (
    token_obtain_class_documentation,
    token_obtain_pair_post_documentation,
    token_refresh_class_documentation,
    token_refresh_post_documentation,
    token_verify_class_documentation,
    token_verify_post_documentation,
    logout_documentation,
    social_auth_documentation,
    social_auth_get_method_documentation,
    social_auth_post_method_documentation,
)
##############################################################################################



#! CustomProviderAuthView
custom_provider_auth_class = extend_schema(
    tags=["Social Authentication"],
    description=social_auth_documentation,
    responses=OpenApiResponse
)

custom_provider_auth_get = extend_schema(
    description=social_auth_get_method_documentation,
    parameters=[
        OpenApiParameter(
            name='provider',
            type=OpenApiTypes.STR,
            location=OpenApiParameter.PATH,
            description='Provider name, EX: google-oauth2/facebook',
            required=True
        ),
        OpenApiParameter(
            name='redirect_uri',
            type=OpenApiTypes.STR,
            location=OpenApiParameter.QUERY,
            description='Redirect URI after successfull Authentication, EX: http://localhost:3000',
            required=True
        )
    ],
)

custom_provider_auth_post = extend_schema(
    description=social_auth_post_method_documentation,
    parameters=[
        OpenApiParameter(
            name='provider',
            type=OpenApiTypes.STR,
            location=OpenApiParameter.PATH,
            description='Provider name, EX: google-oauth2/facebook',
            required=True
        ),
        OpenApiParameter(
            name='state',
            type=OpenApiTypes.STR,
            location=OpenApiParameter.QUERY,
            description='Google oauth state',
            required=True
        ),
        OpenApiParameter(
            name='code',
            type=OpenApiTypes.STR,
            location=OpenApiParameter.QUERY,
            description='Google oauth code',
            required=True
        ),
        OpenApiParameter(
            name='state',
            type=OpenApiTypes.STR,
            location=OpenApiParameter.COOKIE,
            description='Google oauth state',
            required=True
        )
    ],
)





#! CustomTokenObtainPairView
custom_token_obtain_pair_class = extend_schema(
    tags=["Authentication"],
    description=token_obtain_class_documentation,
    responses=OpenApiResponse
)

custom_token_obtain_pair_post = extend_schema(
    description=token_obtain_pair_post_documentation,
)





#! CustomTokenRefreshView
custom_token_refresh_class = extend_schema(
    tags=["Authentication"],
    description=token_refresh_class_documentation,
    responses=OpenApiResponse
)

custom_token_refresh_post = extend_schema(
    description=token_refresh_post_documentation,
)





#! CustomTokenVerifyView
custom_token_verify_class = extend_schema(
    tags=["Authentication"],
    description=token_verify_class_documentation,
    responses=OpenApiResponse
)

custom_token_verify_post = extend_schema(
    description=token_verify_post_documentation,
)





#! Logout
logout_class = extend_schema(
    tags=["Authentication"],
    description=logout_documentation,
    responses=OpenApiResponse
    
)

logout_post = extend_schema(
    description=logout_documentation,
    request=None,
    responses={
        204: OpenApiResponse(description="Successfully logged out"),
    }
)





