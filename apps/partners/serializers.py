
from rest_framework import serializers
from .models import Partner

class PartnerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Partner
        fields = ['id','name','mobile','age','gender','profile_photo','bio','languages','skills','call_rate','video_rate','wallet_balance','rating','status','online_status','verification_status','created_at']
        read_only_fields = ['wallet_balance','rating','status','online_status','verification_status','created_at']

class PartnerApplySerializer(serializers.Serializer):
    name = serializers.CharField(max_length=120)
    age = serializers.IntegerField(min_value=18, max_value=99)
    gender = serializers.ChoiceField(choices=['male','female','other'], required=False)
    bio = serializers.CharField(required=False, allow_blank=True)
    languages = serializers.CharField(required=False, allow_blank=True)
    skills = serializers.CharField(required=False, allow_blank=True)
    city = serializers.CharField(required=False, allow_blank=True)
    state = serializers.CharField(required=False, allow_blank=True)
    agency_name = serializers.CharField(required=False, allow_blank=True)

class KYCDocumentUploadSerializer(serializers.Serializer):
    doc_type = serializers.ChoiceField(choices=['selfie','id_front','id_back'])
    file = serializers.FileField()

class BankDetailsSerializer(serializers.Serializer):
    upi_id = serializers.CharField(required=False, allow_blank=True)
    bank_account = serializers.CharField(required=False, allow_blank=True)
    ifsc = serializers.CharField(required=False, allow_blank=True)
