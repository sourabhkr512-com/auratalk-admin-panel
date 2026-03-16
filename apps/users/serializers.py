
from rest_framework import serializers
from .models import User

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id','name','mobile','email','gender','wallet_balance','country','language','profile_image','is_blocked','created_at']
        read_only_fields = ['id','wallet_balance','is_blocked','created_at']

class UserUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['name','email','gender','country','language','profile_image']

class SendOTPSerializer(serializers.Serializer):
    mobile = serializers.CharField(max_length=20)
    purpose = serializers.ChoiceField(choices=['user_login','partner_login'])

class VerifyOTPSerializer(serializers.Serializer):
    mobile = serializers.CharField(max_length=20)
    otp = serializers.CharField(max_length=6)
    purpose = serializers.ChoiceField(choices=['user_login','partner_login'])
