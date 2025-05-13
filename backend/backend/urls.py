from django.contrib import admin
from django.urls import path, include
from drf_spectacular.views import (
    SpectacularAPIView, 
    SpectacularSwaggerView
)
from django.conf import settings
from apps.customauth.urls import social_urlpatterns
from ui.views import (
    homepage_view, 
    error_404_view, 
    error_500_view
)
##############################################################################################

def api_url(path: str) -> str:
    """Helper function to prefix API paths"""
    return f'{settings.API_PREFIX}/{path.lstrip("/")}'

urlpatterns = [
    # Homepage
    path('', homepage_view, name='homepage'),

    # Admin Panel
    path(api_url('admin/'), admin.site.urls),

    # Djoser User authentication
    path(api_url('user-account/'), include('users.urls')),

    # Djoser Social authentication
    path(api_url('social-auth/'), include(social_urlpatterns)),

    # Djoser custom - JWT authentication (overriden)
    path(api_url('user-auth/'), include('customauth.urls')),

    # Analyzer
    path(api_url('resume-analyzer/'), include('analyzer.urls')),

    # Newsletter
    path(api_url('newsletter/'), include('newsletter.urls')),

    # Shared
    path(api_url('shared/'), include('shared.urls')),

    # Pricing
    path(api_url('pricing/'), include('pricing.urls')),

    # Wallet
    path(api_url('wallet/'), include('wallet.urls')),

    # Swagger API documentation
    path(api_url('docs/schema/'), SpectacularAPIView.as_view(), name="schema"),
    path(api_url('docs/schema/ui/'), SpectacularSwaggerView.as_view()),
]

# Error handling
handler404 = error_404_view
handler500 = error_500_view
