from .comments import (
    SendContactEmailView_class_documentation,
    SendContactEmailView_post_documentation
)
from drf_spectacular.utils import extend_schema
from utils.api_response_serializer import ApiResponseSerializer
from .serializers import SendContactEmailViewSerializer
##############################################################################################



#! Send Contact Email
send_contact_email_class = extend_schema(
    tags=["Shared"],
    description=SendContactEmailView_class_documentation,
)

send_contact_email_post = extend_schema(
    description=SendContactEmailView_post_documentation,
    responses=ApiResponseSerializer,
    request=SendContactEmailViewSerializer,
)
