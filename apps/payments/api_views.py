
from django.db import transaction
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from apps.wallet.models import Wallet, Transaction
from apps.partners.models import Partner

from .models import RechargePack, Payment, Withdrawal
from .serializers import RechargePackSerializer, CreateRechargeSerializer, WithdrawalRequestSerializer

@api_view(['GET'])
def recharge_packs(request):
    qs = RechargePack.objects.filter(status=True).order_by('price')
    return Response(RechargePackSerializer(qs, many=True).data)


@api_view(['POST'])
def recharge(request):
    ser = CreateRechargeSerializer(data=request.data)
    ser.is_valid(raise_exception=True)

    try:
        pack = RechargePack.objects.get(id=ser.validated_data['pack_id'], status=True)
    except RechargePack.DoesNotExist:
        return Response({'detail':'Pack not found.'}, status=status.HTTP_404_NOT_FOUND)

    with transaction.atomic():
        payment = Payment.objects.create(
            user=request.user,
            amount=pack.price,
            payment_method=ser.validated_data['payment_method'],
            status=Payment.Status.SUCCESS,
            payment_id=f"demo_{request.user.id}_{pack.id}",
        )

        wallet, _ = Wallet.objects.get_or_create(user=request.user)
        coins_total = pack.coins + pack.bonus_coins
        wallet.balance += coins_total
        wallet.total_recharge += pack.price
        wallet.save()

        Transaction.objects.create(user=request.user, amount=pack.price, type=Transaction.TxnType.CREDIT, reason=f"Recharge pack {pack.name}")

    return Response({'success': True, 'payment_id': payment.payment_id, 'coins_added': coins_total})


@api_view(['POST'])
def withdraw(request):
    ser = WithdrawalRequestSerializer(data=request.data)
    ser.is_valid(raise_exception=True)

    if not hasattr(request.user, 'partner'):
        return Response({'detail':'Partner profile not found for this account.'}, status=status.HTTP_400_BAD_REQUEST)

    partner: Partner = request.user.partner

    wd = Withdrawal.objects.create(
        partner=partner,
        amount=ser.validated_data['amount'],
        upi_id=ser.validated_data['upi_id'],
    )
    return Response({'success': True, 'withdrawal_id': wd.id})
