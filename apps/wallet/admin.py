from django.contrib import admin

from .models import Wallet, Transaction


@admin.register(Wallet)
class WalletAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'balance', 'total_recharge', 'total_spent', 'updated_at')
    search_fields = ('user__mobile', 'user__name')
    ordering = ('-id',)


@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'type', 'amount', 'reason', 'status', 'created_at')
    list_filter = ('type', 'status', 'created_at')
    search_fields = ('user__mobile', 'reason')
    ordering = ('-id',)
