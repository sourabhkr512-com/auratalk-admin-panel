
from django.urls import path
from . import api_views

urlpatterns = [
    path('login', api_views.verify_otp, name='login'),
    path('register', api_views.verify_otp, name='register'),
    path('send-otp', api_views.send_otp, name='send-otp'),
    path('verify-otp', api_views.verify_otp, name='verify-otp'),
    path('profile', api_views.profile, name='profile'),
    path('profile/update', api_views.profile_update, name='profile-update'),
]
