from .comments import (
    AnalyzeResumeView_documentation, 
    analizer_documentation, 
    group_results_by_analysis_documentation, 
    GroupResultsByAnalysisView_documentation,
    DeleteAllAnalysisResultsView_documentation,
    delete_all_analysis_results_documentation,
    DeleteAnalysisGroupView_documentation,
    delete_analysis_group_documentation,
    DeleteSingleAnalysisResultView_documentation,
    delete_single_analysis_result_documentation,
    GetAnalysisByAnalysisUUIDView_documentation,
    get_analysis_by_analysis_uuid_documentation,
    GetRecentAnalysisResultsView_class_documentation,
    GetRecentAnalysisResultsView_get_documentation
)
from .serializers import (
    AnalyzeResumeRequestSerializer
)
from utils.api_response_serializer import ApiResponseSerializer
from drf_spectacular.utils import extend_schema, OpenApiParameter
from drf_spectacular.types import OpenApiTypes
##############################################################################################



#! Analyze Resume
analyzer_class = extend_schema(
    tags=["Analyzer"],
    responses=ApiResponseSerializer,
    description=AnalyzeResumeView_documentation,
)

analyzer_post = extend_schema(
    description=analizer_documentation,
    request=AnalyzeResumeRequestSerializer,
)





#! Group Results By Analysis
group_results_by_analysis_class = extend_schema(
    tags=["Analyzer"],
    responses=ApiResponseSerializer,
    description=GroupResultsByAnalysisView_documentation,
)

group_results_by_analysis_get = extend_schema(
    description=group_results_by_analysis_documentation,
)





#! Get Analysis By Analysis UUID
get_analysis_by_analysis_uuid_class = extend_schema(
    tags=["Analyzer"],
    responses=ApiResponseSerializer,
    description=GetAnalysisByAnalysisUUIDView_documentation,
)

get_analysis_by_analysis_uuid_get = extend_schema(
    description=get_analysis_by_analysis_uuid_documentation,
    parameters=[
        OpenApiParameter(
            name='analysis_uuid',
            type=OpenApiTypes.UUID,
            location=OpenApiParameter.PATH,
            description='UUID of the analysis',
            required=True
        )
    ],
)





#! Delete All Analysis Results
delete_all_analysis_results_class = extend_schema(
    tags=["Analyzer"],
    responses=ApiResponseSerializer,
    description=DeleteAllAnalysisResultsView_documentation,
)

delete_all_analysis_results_delete = extend_schema(
    description=delete_all_analysis_results_documentation,
)





#! Delete Analysis Group
delete_analysis_group_class = extend_schema(
    tags=["Analyzer"],
    responses=ApiResponseSerializer,
    description=DeleteAnalysisGroupView_documentation,
)

delete_analysis_group_delete = extend_schema(
    description=delete_analysis_group_documentation,
    parameters=[
        OpenApiParameter(
            name='analysis_uuid',
            type=OpenApiTypes.UUID,
            location=OpenApiParameter.PATH,
            description='UUID of the analysis',
            required=True
        )
    ],
)





#! Delete Single Analysis Result
delete_single_analysis_result_class = extend_schema(
    tags=["Analyzer"],
    responses=ApiResponseSerializer,
    description=DeleteSingleAnalysisResultView_documentation,
)

delete_single_analysis_result_delete = extend_schema(
    description=delete_single_analysis_result_documentation,
    parameters=[
        OpenApiParameter(
            name='analysis_result_id',
            type=OpenApiTypes.INT,
            location=OpenApiParameter.PATH,
            description='ID of the single Analysis result',
            required=True
        )
    ],
)





#! Get Recent Analysis Results
get_recent_analysis_results_class = extend_schema(
    tags=["Analyzer"],
    responses=ApiResponseSerializer,
    description=GetRecentAnalysisResultsView_class_documentation,
)

get_recent_analysis_results_get = extend_schema(
    description=GetRecentAnalysisResultsView_get_documentation,
    parameters=[
        OpenApiParameter(
            name='limit',
            type=OpenApiTypes.INT,
            location=OpenApiParameter.QUERY,
            description='Limit the number of results (Can be provided | default 5)',
            required=False
        )
    ],
)











