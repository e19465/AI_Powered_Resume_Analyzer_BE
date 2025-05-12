from .comments import (
    PricingTierCreateAPIView_class_documentation,
    PricingTierCreateAPIView_post_documentation,
    PricingTierDeleteAPIView_class_documentation,
    PricingTierDeleteAPIView_delete_documentation,
    PricingTierDetailAPIView_class_documentation,
    PricingTierDetailAPIView_get_documentation,
    PricingTierListAPIView_class_documentation,
    PricingTierListAPIView_get_documentation,
    PricingTierUpdateAPIView_class_documentation,
    PricingTierUpdateAPIView_put_documentation
)
from .serializers import PricingTierSerializer
from utils.api_response_serializer import ApiResponseSerializer
from drf_spectacular.utils import extend_schema, OpenApiParameter
from drf_spectacular.types import OpenApiTypes
##############################################################################################

#! Add pricing
add_pricing_class = extend_schema(
    tags=["Pricing"],
    responses=ApiResponseSerializer,
    description=PricingTierCreateAPIView_class_documentation,
)

add_pricing_post = extend_schema(
    description=PricingTierCreateAPIView_post_documentation,
    request=PricingTierSerializer,
)


#! Get All pricing
get_all_pricing_class = extend_schema(
    tags=["Pricing"],
    responses=ApiResponseSerializer,
    description=PricingTierListAPIView_class_documentation,
)

get_all_pricing_get = extend_schema(
    description=PricingTierListAPIView_get_documentation,
)


#! Get one pricing
get_one_pricing_class = extend_schema(
    tags=["Pricing"],
    responses=ApiResponseSerializer,
    description=PricingTierDetailAPIView_class_documentation,
)

get_one_pricing_get = extend_schema(
    description=PricingTierDetailAPIView_get_documentation,
    parameters=[
        OpenApiParameter(
            name='pricing_id',
            type=OpenApiTypes.INT,
            location=OpenApiParameter.PATH,
            description='Pricing Tier Id',
            required=True
        )
    ],
)


#! Update pricing
update_pricing_class = extend_schema(
    tags=["Pricing"],
    responses=ApiResponseSerializer,
    description=PricingTierUpdateAPIView_class_documentation,
)

update_pricing_put = extend_schema(
    description=PricingTierUpdateAPIView_put_documentation,
    request=PricingTierSerializer,
    parameters=[
        OpenApiParameter(
            name='pricing_id',
            type=OpenApiTypes.INT,
            location=OpenApiParameter.PATH,
            description='Pricing Tier Id',
            required=True
        )
    ],
)


#! Delete pricing
delete_pricing_class = extend_schema(
    tags=["Pricing"],
    responses=ApiResponseSerializer,
    description=PricingTierDeleteAPIView_class_documentation,
)

delete_pricing_delete = extend_schema(
    description=PricingTierDeleteAPIView_delete_documentation,
    request=PricingTierSerializer,
    parameters=[
        OpenApiParameter(
            name='pricing_id',
            type=OpenApiTypes.INT,
            location=OpenApiParameter.PATH,
            description='Pricing Tier Id',
            required=True
        )
    ],
)