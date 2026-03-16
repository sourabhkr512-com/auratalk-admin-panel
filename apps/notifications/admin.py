from django.contrib import admin

from .models import Notification


@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'target', 'created_at')
    list_filter = ('target', 'created_at')
    search_fields = ('title', 'message')
    ordering = ('-id',)
