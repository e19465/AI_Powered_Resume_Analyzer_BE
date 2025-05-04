from django.urls import path
from .views import SendContactEmailView

urlpatterns = [
    path('send-contact-email/', SendContactEmailView.as_view(), name='send-contact-email'),
]

