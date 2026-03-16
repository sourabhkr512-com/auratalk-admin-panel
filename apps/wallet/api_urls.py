
from django.urls import path
from . import api_views

urlpatterns = [
    path('wallet', api_views.wallet_detail, name='wallet'),
]
