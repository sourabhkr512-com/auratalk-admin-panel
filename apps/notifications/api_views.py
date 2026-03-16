
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from .models import Notification

@api_view(['POST'])
def send_notification(request):
    title = (request.data.get('title') or '').strip()
    message = (request.data.get('message') or '').strip()
    target = request.data.get('target') or 'all_users'

    if not title or not message:
        return Response({'detail': 'title and message required'}, status=status.HTTP_400_BAD_REQUEST)

    n = Notification.objects.create(title=title, message=message, target=target)
    return Response({'success': True, 'notification_id': n.id})
