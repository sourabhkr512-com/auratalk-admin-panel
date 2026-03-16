from django.contrib import admin

from .models import Call


@admin.register(Call)
class CallAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'partner', 'call_type', 'start_time', 'end_time', 'duration', 'coins_used', 'call_status')
    list_filter = ('call_type', 'call_status', 'start_time')
    search_fields = ('user__mobile', 'partner__mobile', 'partner__name')
    ordering = ('-id',)
