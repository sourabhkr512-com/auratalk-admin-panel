from django.urls import path
from . import api_views

urlpatterns = [
    path('reports/calls.csv', api_views.calls_csv, name='calls-csv'),
    path('reports/earnings.csv', api_views.earnings_csv, name='earnings-csv'),
]
