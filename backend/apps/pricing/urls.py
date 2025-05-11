from django.urls import path
from .views import (
    PricingTierCreateAPIView,
    PricingTierListAPIView,
    PricingTierDetailAPIView,
    PricingTierUpdateAPIView,
    PricingTierDeleteAPIView,
)
##############################################################################################

urlpatterns = [
    path('create/', PricingTierCreateAPIView.as_view(), name='pricing-tier-create'),
    path('list/', PricingTierListAPIView.as_view(), name='pricing-tier-list'),
    path('detail/<int:pricing_id>/', PricingTierDetailAPIView.as_view(), name='pricing-tier-detail'),
    path('update/<int:pricing_id>/', PricingTierUpdateAPIView.as_view(), name='pricing-tier-update'),
    path('delete/<int:pricing_id>/', PricingTierDeleteAPIView.as_view(), name='pricing-tier-delete'),
]
