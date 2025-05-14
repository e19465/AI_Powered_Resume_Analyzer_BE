from django.urls import path
from .views import (
    CreatePlanView, 
    ListPlansView, 
    GetSinglePlanView, 
    UpdatePlanView, 
    DeletePlanView,
    AvailabeCreditsAnalysisCountView,
    GetUserPlanView,
)
##############################################################################################

urlpatterns = [
    # Plans
    path('plans/list/', ListPlansView.as_view(), name='list-plans'),
    path('plans/create/', CreatePlanView.as_view(), name='create-plan'),
    path('plans/single/<int:plan_id>/', GetSinglePlanView.as_view(), name='get-single-plan'),
    path('plans/update/<int:plan_id>/', UpdatePlanView.as_view(), name='update-plan'),
    path('plans/user-plan/', GetUserPlanView.as_view(), name='get-user-plan'),
    path('plans/delete/<int:plan_id>/', DeletePlanView.as_view(), name='delete-plan'),

    # Credits
    path('credits/available-count/', AvailabeCreditsAnalysisCountView.as_view(), name='available-credits-analysis-count'),
]
