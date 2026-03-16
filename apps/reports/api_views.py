import csv
from django.http import HttpResponse
from django.utils import timezone
from rest_framework.decorators import api_view

from apps.calls.models import Call

@api_view(['GET'])
def calls_csv(request):
    """Download call logs as CSV (admin authenticated via JWT)."""
    resp = HttpResponse(content_type='text/csv')
    resp['Content-Disposition'] = 'attachment; filename="calls.csv"'
    w = csv.writer(resp)
    w.writerow(['id','user_mobile','partner_mobile','call_type','start_time','end_time','duration','coins_used','call_status'])
    for c in Call.objects.select_related('user','partner').order_by('-id')[:50000]:
        w.writerow([c.id, getattr(c.user,'mobile',''), getattr(c.partner,'mobile',''), c.call_type, c.start_time, c.end_time, c.duration, c.coins_used, c.call_status])
    return resp

@api_view(['GET'])
def earnings_csv(request):
    """Simple daily earnings CSV (last 30 days)."""
    from datetime import timedelta
    from django.db.models import Sum
    from django.db.models.functions import TruncDate

    today = timezone.localdate()
    start = today - timedelta(days=29)

    qs = (
        Call.objects.filter(call_status=Call.CallStatus.ENDED, start_time__date__gte=start)
        .annotate(d=TruncDate('start_time'))
        .values('d')
        .annotate(earnings=Sum('coins_used'))
        .order_by('d')
    )

    resp = HttpResponse(content_type='text/csv')
    resp['Content-Disposition'] = 'attachment; filename="earnings_daily.csv"'
    w = csv.writer(resp)
    w.writerow(['date','earnings_rupees_demo'])
    for row in qs:
        w.writerow([row['d'], int(row['earnings'] or 0)])
    return resp
