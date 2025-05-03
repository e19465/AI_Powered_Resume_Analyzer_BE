from django.urls import path
from .views import  (
    NewsLetterSubscribeView, 
    NewsLetterGetAllView, 
    NewsLetterUnsubscribeView, 
    NewsLetterSendUnsubscribeLinkView
)
##############################################################################################


urlpatterns = [
    path('subscribe/', NewsLetterSubscribeView.as_view(), name='newsletter-subscribe'),
    path('get-subscribers/', NewsLetterGetAllView.as_view(), name='newsletter-get-all'),
    path('send-unsubscribe-link/', NewsLetterSendUnsubscribeLinkView.as_view(), name='newsletter-send-unsubscribe-link'),
    path('unsubscribe/', NewsLetterUnsubscribeView.as_view(), name='newsletter-unsubscribe'),
]
