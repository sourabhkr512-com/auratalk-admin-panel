from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as DjangoUserAdmin

from .models import User, OTPRequest


@admin.register(User)
class UserAdmin(DjangoUserAdmin):
    list_display = ('id', 'name', 'mobile', 'email', 'wallet_balance', 'is_blocked', 'is_staff', 'created_at')
    list_filter = ('is_blocked', 'is_staff', 'is_superuser', 'created_at')
    search_fields = ('name', 'mobile', 'email', 'username')
    ordering = ('-id',)

    fieldsets = DjangoUserAdmin.fieldsets + (
        ('Auratalk Fields', {
            'fields': (
                'name', 'mobile', 'gender', 'wallet_balance', 'country', 'language',
                'profile_image', 'is_blocked', 'created_at'
            )
        }),
    )
    readonly_fields = ('created_at',)

    actions = ['block_users', 'unblock_users']

    @admin.action(description='Block selected users')
    def block_users(self, request, queryset):
        queryset.update(is_blocked=True)

    @admin.action(description='Unblock selected users')
    def unblock_users(self, request, queryset):
        queryset.update(is_blocked=False)


@admin.register(OTPRequest)
class OTPRequestAdmin(admin.ModelAdmin):
    list_display = ('id', 'mobile', 'purpose', 'otp', 'is_verified', 'created_at', 'expires_at')
    list_filter = ('purpose', 'is_verified')
    search_fields = ('mobile',)
    ordering = ('-id',)
