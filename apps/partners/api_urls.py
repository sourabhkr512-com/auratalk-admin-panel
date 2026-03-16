
from django.urls import path
from . import api_views

urlpatterns = [
    path('partners', api_views.partners_list, name='partners-list'),
    path('partner/apply', api_views.partner_apply, name='partner-apply'),
    path('upload-document', api_views.upload_document, name='upload-document'),
    path('bank-details', api_views.bank_details, name='bank-details'),
    path('application-submit', api_views.application_submit, name='application-submit'),
    path('application-status', api_views.application_status, name='application-status'),
]
