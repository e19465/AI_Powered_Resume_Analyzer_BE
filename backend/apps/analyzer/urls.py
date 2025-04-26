from django.urls import path
from .views import (
    AnalyzeResumeView, 
    GroupResultsByAnalysisView,
    DeleteAllAnalysisResultsView,
    DeleteAnalysisGroupView,
    DeleteSingleAnalysisResultView
)
##############################################################################################


urlpatterns = [
    # Analyze Resume
    path('analyze-resume/', AnalyzeResumeView.as_view(), name='analyze_resume'),

    # Group Results by Analysis
    path('group-results/', GroupResultsByAnalysisView.as_view(), name='group_results'),

    # Delete Analysis
    path('delete-all-analysis-results/', DeleteAllAnalysisResultsView.as_view(), name='delete_all_analysis_results'),

    # Delete Analysis Group
    path('delete-analysis-group/<str:analysis_uuid>/', DeleteAnalysisGroupView.as_view(), name='delete_analysis_group'),

    # Delete Analysis Result
    path('delete-analysis-result/<str:analysis_result_id>/', DeleteSingleAnalysisResultView.as_view(), name='delete_analysis_result'),
]