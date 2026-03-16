
import random
from datetime import timedelta

from django.utils import timezone
from django.contrib.auth import get_user_model

from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response

from rest_framework_simplejwt.tokens import RefreshToken

from .models import OTPRequest
from .serializers import SendOTPSerializer, VerifyOTPSerializer, UserSerializer, UserUpdateSerializer

User = get_user_model()


def _jwt_for_user(user):
    refresh = RefreshToken.for_user(user)
    return {
        'refresh': str(refresh),
        'access': str(refresh.access_token),
    }


@api_view(['POST'])
@permission_classes([AllowAny])
def send_otp(request):
    ser = SendOTPSerializer(data=request.data)
    ser.is_valid(raise_exception=True)
    mobile = ser.validated_data['mobile']
    purpose = ser.validated_data['purpose']

    otp = f"{random.randint(100000, 999999)}"
    OTPRequest.objects.create(
        mobile=mobile,
        purpose=purpose,
        otp=otp,
        expires_at=timezone.now() + timedelta(minutes=5),
    )

    payload = {'success': True, 'message': 'OTP sent (demo).', 'debug_otp': otp}
    return Response(payload)


@api_view(['POST'])
@permission_classes([AllowAny])
def verify_otp(request):
    ser = VerifyOTPSerializer(data=request.data)
    ser.is_valid(raise_exception=True)
    mobile = ser.validated_data['mobile']
    otp = ser.validated_data['otp']
    purpose = ser.validated_data['purpose']

    qs = OTPRequest.objects.filter(mobile=mobile, purpose=purpose, is_verified=False).order_by('-id')
    if not qs.exists():
        return Response({'detail': 'OTP not found.'}, status=status.HTTP_400_BAD_REQUEST)

    req = qs.first()
    if req.is_expired:
        return Response({'detail': 'OTP expired.'}, status=status.HTTP_400_BAD_REQUEST)
    if req.otp != otp:
        return Response({'detail': 'Invalid OTP.'}, status=status.HTTP_400_BAD_REQUEST)

    req.is_verified = True
    req.save(update_fields=['is_verified'])

    user, _ = User.objects.get_or_create(mobile=mobile, defaults={'username': mobile, 'name': mobile})

    return Response({
        'success': True,
        'tokens': _jwt_for_user(user),
        'user': UserSerializer(user).data,
    })


@api_view(['GET'])
def profile(request):
    return Response(UserSerializer(request.user).data)


@api_view(['PUT', 'PATCH'])
def profile_update(request):
    ser = UserUpdateSerializer(request.user, data=request.data, partial=True)
    ser.is_valid(raise_exception=True)
    ser.save()
    return Response(UserSerializer(request.user).data)
