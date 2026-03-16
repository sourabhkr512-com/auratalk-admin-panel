
from django.urls import path
from . import api_views

urlpatterns = [
    path('notifications/send', api_views.send_notification, name='send-notification'),
]
