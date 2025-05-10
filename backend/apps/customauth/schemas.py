from drf_spectacular.utils import extend_schema, OpenApiResponse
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
##############################################################################################



#! CustomProviderAuthView
custom_provider_auth_class = extend_schema(
    tags=["Social Authentication"],
    description=social_auth_documentation,
)

custom_provider_auth_post = extend_schema(
    description=social_auth_post_method_documentation,
)





#! CustomTokenObtainPairView
custom_token_obtain_pair_class = extend_schema(
    tags=["Authentication"],
    description=token_obtain_class_documentation,
)

custom_token_obtain_pair_post = extend_schema(
    description=token_obtain_pair_post_documentation,
)





#! CustomTokenRefreshView
custom_token_refresh_class = extend_schema(
    tags=["Authentication"],
    description=token_refresh_class_documentation,
)

custom_token_refresh_post = extend_schema(
    description=token_refresh_post_documentation,
)





#! CustomTokenVerifyView
custom_token_verify_class = extend_schema(
    tags=["Authentication"],
    description=token_verify_class_documentation,
)

custom_token_verify_post = extend_schema(
    description=token_verify_post_documentation,
)





#! Logout
logout_class = extend_schema(
    tags=["Authentication"],
    description=logout_documentation,
    
)

logout_post = extend_schema(
    description=logout_documentation,
    request=None,
    responses={
        204: OpenApiResponse(description="Successfully logged out"),
    }
)





