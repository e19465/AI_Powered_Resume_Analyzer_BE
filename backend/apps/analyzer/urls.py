from django.urls import path
from .views import (
    AnalyzeResumeView, 
    GroupResultsByAnalysisView,
    DeleteAllAnalysisResultsView,
    DeleteAnalysisGroupView,
    DeleteSingleAnalysisResultView,
    GetAnalysisByAnalysisUUIDView,
    GetRecentAnalysisResultsView
)
##############################################################################################


urlpatterns = [
    # Analyze Resume
    path('analyze-resume/', AnalyzeResumeView.as_view(), name='analyze_resume'),

    # Group Results by Analysis
    path('group-results/', GroupResultsByAnalysisView.as_view(), name='group_results'),

    # Get Analysis by Analysis UUID
    path('get-analysis/<str:analysis_uuid>/', GetAnalysisByAnalysisUUIDView.as_view(), name='get_analysis_by_analysis_uuid'),

    # Delete Analysis
    path('delete-all-analysis-results/', DeleteAllAnalysisResultsView.as_view(), name='delete_all_analysis_results'),

    # Delete Analysis Group
    path('delete-analysis-group/<str:analysis_uuid>/', DeleteAnalysisGroupView.as_view(), name='delete_analysis_group'),

    # Delete Analysis Result
    path('delete-analysis-result/<int:analysis_result_id>/', DeleteSingleAnalysisResultView.as_view(), name='delete_analysis_result'),

    # Get Recent Analysis Results
    path('recent-resume-analyses/', GetRecentAnalysisResultsView.as_view(), name='get_recent_analysis_results'),
]