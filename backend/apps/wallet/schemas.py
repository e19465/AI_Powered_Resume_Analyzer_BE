from .comments import (
    GetUserPlanView_class_documentation,
    GetUserPlanView_get_documentation,
    ListPlansView_class_documentation,
    ListPlansView_get_documentation,
    CreatePlanView_class_documentation,
    CreatePlanView_post_documentation,
    GetSinglePlanView_class_documentation,
    GetSinglePlanView_get_documentation,
    UpdatePlanView_class_documentation,
    UpdatePlanView_put_documentation,
    DeletePlanView_class_documentation,
    DeletePlanView_delete_documentation,
    AvailabeCreditsAnalysisCountView_class_documentation,
    AvailabeCreditsAnalysisCountView_get_documentation
)
from utils.api_response_serializer import ApiResponseSerializer
from drf_spectacular.utils import extend_schema, OpenApiParameter
from drf_spectacular.types import OpenApiTypes
from .serializers import PlanSerializer
##############################################################################################



#! Create a new plan
create_plan_class = extend_schema(
    tags=["Plans"],
    responses=ApiResponseSerializer,
    description=CreatePlanView_class_documentation,
)

create_plan_post = extend_schema(
    description=CreatePlanView_post_documentation,
    request=PlanSerializer,
)



#! List all plans
list_plans_class = extend_schema(
    tags=["Plans"],
    responses=ApiResponseSerializer,
    description=ListPlansView_class_documentation,
)

list_plans_get = extend_schema(
    description=ListPlansView_get_documentation,
)




#! Get a single plan
get_single_plan_class = extend_schema(
    tags=["Plans"],
    responses=ApiResponseSerializer,
    description=GetSinglePlanView_class_documentation,
)

get_single_plan_get = extend_schema(
    description=GetSinglePlanView_get_documentation,
    parameters=[
        OpenApiParameter(
            name='plan_id',
            type=OpenApiTypes.INT,
            location=OpenApiParameter.PATH,
            description='ID of the plan',
            required=True
        )
    ],
)





#! Update a plan
update_plan_class = extend_schema(
    tags=["Plans"],
    responses=ApiResponseSerializer,
    description=UpdatePlanView_class_documentation,
)

update_plan_put = extend_schema(
    description=UpdatePlanView_put_documentation,
    request=PlanSerializer,
    parameters=[
        OpenApiParameter(
            name='plan_id',
            type=OpenApiTypes.INT,
            location=OpenApiParameter.PATH,
            description='ID of the plan',
            required=True
        )
    ],
)




#! Delete a plan
delete_plan_class = extend_schema(
    tags=["Plans"],
    responses=ApiResponseSerializer,
    description=DeletePlanView_class_documentation,
)

delete_plan_delete = extend_schema(
    description=DeletePlanView_delete_documentation,
    parameters=[
        OpenApiParameter(
            name='plan_id',
            type=OpenApiTypes.INT,
            location=OpenApiParameter.PATH,
            description='ID of the plan',
            required=True
        )
    ],
)





#! Available credits and analysis count
availabe_credits_analysis_count_class = extend_schema(
    tags=["Plans"],
    responses=ApiResponseSerializer,
    description=AvailabeCreditsAnalysisCountView_class_documentation,
)

availabe_credits_analysis_count_get = extend_schema(
    description=AvailabeCreditsAnalysisCountView_get_documentation,
)









#! Get user's plan
get_user_plan_class = extend_schema(
    tags=["Plans"],
    responses=ApiResponseSerializer,
    description=GetUserPlanView_class_documentation,
)

get_user_plan_get = extend_schema(
    description=GetUserPlanView_get_documentation,
)