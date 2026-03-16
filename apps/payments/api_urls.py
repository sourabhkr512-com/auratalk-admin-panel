
from django.urls import path
from . import api_views

urlpatterns = [
    path('recharge-packs', api_views.recharge_packs, name='recharge-packs'),
    path('recharge', api_views.recharge, name='recharge'),
    path('withdraw', api_views.withdraw, name='withdraw'),
]
