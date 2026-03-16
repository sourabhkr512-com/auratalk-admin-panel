
from django.urls import path
from . import api_views

urlpatterns = [
    path('settings', api_views.settings_list, name='settings-list'),
]
