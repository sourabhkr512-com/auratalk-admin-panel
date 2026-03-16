import json
from datetime import timedelta

from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.utils import timezone
from django.db.models import Count, Sum
from django.db.models.functions import TruncDate

from apps.users.models import User
from apps.partners.models import Partner
from apps.calls.models import Call
from apps.payments.models import Payment, Withdrawal
from apps.wallet.models import Wallet

@login_required(login_url='/admin/login/')
def dashboard(request):
    today = timezone.localdate()
    start = today - timedelta(days=6)

    total_users = User.objects.count()
    total_partners = Partner.objects.count()
    approved_partners = Partner.objects.filter(status=Partner.Status.APPROVED).count()

    active_calls = Call.objects.filter(call_status=Call.CallStatus.STARTED).count()

    total_earnings = Call.objects.filter(call_status=Call.CallStatus.ENDED).aggregate(s=Sum('coins_used'))['s'] or 0
    today_earnings = Call.objects.filter(call_status=Call.CallStatus.ENDED, start_time__date=today).aggregate(s=Sum('coins_used'))['s'] or 0

    total_recharge = Payment.objects.filter(status=Payment.Status.SUCCESS).aggregate(s=Sum('amount'))['s'] or 0
    failed_payments = Payment.objects.filter(status=Payment.Status.FAILED).count()

    pending_withdrawals = Withdrawal.objects.filter(status=Withdrawal.Status.PENDING).count()
    pending_withdrawal_amount = Withdrawal.objects.filter(status=Withdrawal.Status.PENDING).aggregate(s=Sum('amount'))['s'] or 0

    daily = (
        Call.objects.filter(start_time__date__gte=start)
        .annotate(d=TruncDate('start_time'))
        .values('d')
        .annotate(
            calls=Count('id'),
            earnings=Sum('coins_used'),
        )
        .order_by('d')
    )

    by_day = {row['d']: row for row in daily}
    labels, earnings, calls = [], [], []
    for i in range(7):
        d = start + timedelta(days=i)
        labels.append(d.strftime('%d %b'))
        row = by_day.get(d)
        earnings.append(int(row['earnings'] or 0) if row else 0)
        calls.append(int(row['calls'] or 0) if row else 0)

    ctx = {
        'kpis': {
            'total_users': total_users,
            'total_partners': total_partners,
            'approved_partners': approved_partners,
            'active_calls': active_calls,
            'total_earnings': int(total_earnings),
            'today_earnings': int(today_earnings),
            'total_recharge': int(total_recharge),
            'failed_payments': failed_payments,
            'pending_withdrawals': pending_withdrawals,
            'pending_withdrawal_amount': int(pending_withdrawal_amount),
        },
        'chart': {
            'labels': json.dumps(labels),
            'earnings': json.dumps(earnings),
            'calls': json.dumps(calls),
        }
    }
    return render(request, 'dashboard/index.html', ctx)
