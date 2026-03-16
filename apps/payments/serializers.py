
from rest_framework import serializers
from .models import RechargePack

class RechargePackSerializer(serializers.ModelSerializer):
    class Meta:
        model = RechargePack
        fields = '__all__'

class CreateRechargeSerializer(serializers.Serializer):
    pack_id = serializers.IntegerField()
    payment_method = serializers.ChoiceField(choices=['razorpay','stripe','paytm'])

class WithdrawalRequestSerializer(serializers.Serializer):
    amount = serializers.DecimalField(max_digits=12, decimal_places=2)
    upi_id = serializers.CharField(max_length=120)
