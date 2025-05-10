from drf_spectacular.types import OpenApiTypes
from drf_spectacular.utils import OpenApiParameter, extend_schema
from utils.api_response_serializer import ApiResponseSerializer
from .serializers import (
    NewsLetterSendSubscribeLinkSerializer,
    NewsLetterSubscribeViewSerializer,
    NewsLetterSendUnsubscribeLinkSerializer
)
from .comments import (
    NewsLetterGetAllView_class_documentation,
    NewsLetterGetAllView_get_documentation,
    NewsLetterUnsubscribeView_class_documentation,
    NewsLetterUnsubscribeView_delete_documentation,
    NewsLetterSendSubscribeLinkView_class_documentation,
    NewsLetterSendSubscribeLinkView_post_documentation,
    NewsLetterSubscribeView_class_documentation,
    NewsLetterSubscribeView_post_documentation,
    NewsLetterSendUnsubscribeLinkView_class_documentation,
    NewsLetterSendUnsubscribeLinkView_post_documentation
)
##############################################################################################



#! Send Subscribe Link
news_letter_send_subscribe_link_class = extend_schema(
    tags=["Newsletter"],
    responses=ApiResponseSerializer,
    description=NewsLetterSendSubscribeLinkView_class_documentation,
)

news_letter_send_subscribe_link_post = extend_schema(
    description=NewsLetterSendSubscribeLinkView_post_documentation,
    request=NewsLetterSendSubscribeLinkSerializer,
)





#! Subscribe
news_letter_subscribe_class = extend_schema(
    tags=["Newsletter"],
    responses=ApiResponseSerializer,
    description=NewsLetterSubscribeView_class_documentation,
)

news_letter_subscribe_post = extend_schema(
    description=NewsLetterSubscribeView_post_documentation,
    request=NewsLetterSubscribeViewSerializer,
)





#! Get All
news_letter_get_all_class = extend_schema(
    tags=["Newsletter"],
    responses=ApiResponseSerializer,
    description=NewsLetterGetAllView_class_documentation,
)

news_letter_get_all_get = extend_schema(
    description=NewsLetterGetAllView_get_documentation,
)





#! Send Unsubscribe Link
news_letter_send_unsubscribe_link_class = extend_schema(
    tags=["Newsletter"],
    responses=ApiResponseSerializer,
    description=NewsLetterSendUnsubscribeLinkView_class_documentation,
)

news_letter_send_unsubscribe_link_post = extend_schema(
    description=NewsLetterSendUnsubscribeLinkView_post_documentation,
    request=NewsLetterSendUnsubscribeLinkSerializer,
)





#! Unsubscribe
news_letter_unsubscribe_class = extend_schema(
    tags=["Newsletter"],
    responses=ApiResponseSerializer,
    description=NewsLetterUnsubscribeView_class_documentation,
)

news_letter_unsubscribe_delete = extend_schema(
    description=NewsLetterUnsubscribeView_delete_documentation,
    parameters=[
        OpenApiParameter(
            name='token',
            type=OpenApiTypes.STR,
            location=OpenApiParameter.PATH,
            description='Unsubscribe token',
            required=True
        )
    ],
)