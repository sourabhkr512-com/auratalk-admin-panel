
from django.urls import path
from . import api_views

urlpatterns = [
    path('start-call', api_views.start_call, name='start-call'),
    path('end-call', api_views.end_call, name='end-call'),
    path('call-history', api_views.call_history, name='call-history'),
]
