from django.contrib import admin
from .models import Enquiry


@admin.register(Enquiry)
class EnquiryAdmin(admin.ModelAdmin):
    list_display = ('created_at', 'name', 'phone', 'email', 'product_interested', 'quantity', 'status')
    list_filter = ('status', 'created_at')
    list_editable = ('status',)
    search_fields = ('name', 'phone', 'email', 'product_interested', 'message', 'admin_notes')
    readonly_fields = ('created_at', 'updated_at', 'ip_address')
    
    fieldsets = (
        ("Customer & Lead Information", {
            'fields': ('name', 'phone', 'email', 'created_at', 'ip_address')
        }),
        ("Product Requirements", {
            'fields': ('product_interested', 'quantity', 'message')
        }),
        ("Lead Tracking & Management", {
            'fields': ('status', 'admin_notes', 'updated_at')
        }),
    )

    actions = ['mark_contacted', 'mark_in_progress', 'mark_completed']

    @admin.action(description="Mark selected leads as Contacted")
    def mark_contacted(self, request, queryset):
        queryset.update(status=Enquiry.EnquiryStatus.CONTACTED)

    @admin.action(description="Mark selected leads as Quotation / In Progress")
    def mark_in_progress(self, request, queryset):
        queryset.update(status=Enquiry.EnquiryStatus.IN_PROGRESS)

    @admin.action(description="Mark selected leads as Closed / Fulfilled")
    def mark_completed(self, request, queryset):
        queryset.update(status=Enquiry.EnquiryStatus.COMPLETED)
