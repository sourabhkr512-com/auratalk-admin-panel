from django.contrib import admin

from .models import AppSetting


@admin.register(AppSetting)
class AppSettingAdmin(admin.ModelAdmin):
    list_display = ('id', 'key', 'value', 'updated_at')
    search_fields = ('key', 'value')
    ordering = ('-id',)
