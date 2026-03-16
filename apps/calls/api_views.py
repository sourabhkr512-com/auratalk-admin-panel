
from django.utils import timezone
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from apps.partners.models import Partner
from .models import Call
from .serializers import CallSerializer, StartCallSerializer, EndCallSerializer

@api_view(['POST'])
def start_call(request):
    ser = StartCallSerializer(data=request.data)
    ser.is_valid(raise_exception=True)

    partner_id = ser.validated_data['partner_id']
    call_type = ser.validated_data['call_type']

    try:
        partner = Partner.objects.get(id=partner_id, status=Partner.Status.APPROVED)
    except Partner.DoesNotExist:
        return Response({'detail':'Partner not found/approved.'}, status=status.HTTP_404_NOT_FOUND)

    call = Call.objects.create(
        user=request.user,
        partner=partner,
        call_type=call_type,
        start_time=timezone.now(),
        call_status=Call.CallStatus.STARTED,
    )
    return Response({'success': True, 'call': CallSerializer(call).data})


@api_view(['POST'])
def end_call(request):
    ser = EndCallSerializer(data=request.data)
    ser.is_valid(raise_exception=True)

    call_id = ser.validated_data['call_id']
    end_time = ser.validated_data.get('end_time') or timezone.now()

    try:
        call = Call.objects.get(id=call_id, user=request.user)
    except Call.DoesNotExist:
        return Response({'detail':'Call not found.'}, status=status.HTTP_404_NOT_FOUND)

    call.end_time = end_time
    call.duration = max(0, int((call.end_time - call.start_time).total_seconds()))
    call.coins_used = call.duration
    call.call_status = Call.CallStatus.ENDED
    call.save()

    return Response({'success': True, 'call': CallSerializer(call).data})


@api_view(['GET'])
def call_history(request):
    qs = Call.objects.filter(user=request.user).order_by('-id')
    return Response(CallSerializer(qs, many=True).data)
