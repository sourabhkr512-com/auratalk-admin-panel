
from rest_framework import serializers
from .models import Call

class CallSerializer(serializers.ModelSerializer):
    class Meta:
        model = Call
        fields = '__all__'
        read_only_fields = ['id','duration','coins_used','call_status','created_at','user']

class StartCallSerializer(serializers.Serializer):
    partner_id = serializers.IntegerField()
    call_type = serializers.ChoiceField(choices=['voice','video'])

class EndCallSerializer(serializers.Serializer):
    call_id = serializers.IntegerField()
    end_time = serializers.DateTimeField(required=False)
