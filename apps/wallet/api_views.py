
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Wallet

@api_view(['GET'])
def wallet_detail(request):
    wallet, _ = Wallet.objects.get_or_create(user=request.user)
    return Response({
        'balance': str(wallet.balance),
        'total_recharge': str(wallet.total_recharge),
        'total_spent': str(wallet.total_spent),
    })
