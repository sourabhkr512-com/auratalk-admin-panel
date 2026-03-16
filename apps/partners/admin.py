from django.contrib import admin

from .models import Partner, PartnerApplication, KYCDocument, PartnerBankDetails


@admin.register(Partner)
class PartnerAdmin(admin.ModelAdmin):
    list_display = (
        'id', 'name', 'mobile', 'status', 'online_status', 'verification_status',
        'call_rate', 'video_rate', 'wallet_balance', 'rating', 'created_at'
    )
    list_filter = ('status', 'online_status', 'verification_status', 'created_at')
    search_fields = ('name', 'mobile')
    ordering = ('-id',)

    actions = ['approve_partners', 'reject_partners', 'block_partners']

    @admin.action(description='Approve selected partners')
    def approve_partners(self, request, queryset):
        queryset.update(status=Partner.Status.APPROVED)

    @admin.action(description='Reject selected partners')
    def reject_partners(self, request, queryset):
        queryset.update(status=Partner.Status.REJECTED)

    @admin.action(description='Block selected partners')
    def block_partners(self, request, queryset):
        queryset.update(status=Partner.Status.BLOCKED)


@admin.register(PartnerApplication)
class PartnerApplicationAdmin(admin.ModelAdmin):
    list_display = ('id', 'partner', 'status', 'created_at', 'updated_at')
    list_filter = ('status',)
    search_fields = ('partner__name', 'partner__mobile')
    ordering = ('-id',)


@admin.register(KYCDocument)
class KYCDocumentAdmin(admin.ModelAdmin):
    list_display = ('id', 'partner', 'doc_type', 'file', 'created_at')
    list_filter = ('doc_type',)
    ordering = ('-id',)


@admin.register(PartnerBankDetails)
class PartnerBankDetailsAdmin(admin.ModelAdmin):
    list_display = ('id', 'partner', 'upi_id', 'bank_account', 'ifsc', 'updated_at')
    search_fields = ('partner__mobile', 'upi_id')
    ordering = ('-id',)
