from django.contrib import admin
from django.utils import timezone

from .models import RechargePack, Payment, Withdrawal


@admin.register(RechargePack)
class RechargePackAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'coins', 'price', 'bonus_coins', 'status', 'created_at')
    list_filter = ('status',)
    search_fields = ('name',)
    ordering = ('-id',)


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'amount', 'payment_method', 'status', 'created_at', 'payment_id')
    list_filter = ('payment_method', 'status', 'created_at')
    search_fields = ('user__mobile', 'payment_id')
    ordering = ('-id',)


@admin.register(Withdrawal)
class WithdrawalAdmin(admin.ModelAdmin):
    list_display = ('id', 'partner', 'amount', 'upi_id', 'status', 'request_date', 'processed_date')
    list_filter = ('status', 'request_date')
    search_fields = ('partner__mobile', 'partner__name', 'upi_id')
    ordering = ('-id',)

    actions = ['approve', 'reject', 'mark_processed']

    @admin.action(description='Approve')
    def approve(self, request, queryset):
        queryset.update(status=Withdrawal.Status.APPROVED)

    @admin.action(description='Reject')
    def reject(self, request, queryset):
        queryset.update(status=Withdrawal.Status.REJECTED)

    @admin.action(description='Mark Processed')
    def mark_processed(self, request, queryset):
        queryset.update(status=Withdrawal.Status.PROCESSED, processed_date=timezone.now())
