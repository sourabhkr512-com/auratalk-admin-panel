
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import AppSetting

@api_view(['GET'])
def settings_list(request):
    data = {s.key: s.value for s in AppSetting.objects.all()}
    return Response(data)
