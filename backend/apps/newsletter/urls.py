from django.urls import path
from .views import  (
    NewsLetterSendSubscribeLinkView, 
    NewsLetterGetAllView, 
    NewsLetterUnsubscribeView, 
    NewsLetterSendUnsubscribeLinkView,
    NewsLetterSubscribeView
)
##############################################################################################


urlpatterns = [
    path('send-subscribe-link/', NewsLetterSendSubscribeLinkView.as_view(), name='newsletter-send-subscribe-link'),
    path('get-subscribers/', NewsLetterGetAllView.as_view(), name='newsletter-get-all'),
    path('send-unsubscribe-link/', NewsLetterSendUnsubscribeLinkView.as_view(), name='newsletter-send-unsubscribe-link'),
    path('unsubscribe/<str:token>/', NewsLetterUnsubscribeView.as_view(), name='newsletter-unsubscribe'),
    path('subscribe/', NewsLetterSubscribeView.as_view(), name='newsletter-subscribe'),
]
