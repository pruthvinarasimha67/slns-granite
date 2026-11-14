from django.contrib import admin
from .models import ProcessStep, FinishingCapability


@admin.register(ProcessStep)
class ProcessStepAdmin(admin.ModelAdmin):
    list_display = ('step_number', 'title', 'subtitle', 'is_active')
    list_editable = ('is_active',)
    ordering = ('step_number',)
    search_fields = ('title', 'description', 'key_points')


@admin.register(FinishingCapability)
class FinishingCapabilityAdmin(admin.ModelAdmin):
    list_display = ('name', 'ideal_for', 'display_order', 'is_active')
    list_editable = ('display_order', 'is_active')
    ordering = ('display_order', 'name')
    search_fields = ('name', 'description', 'ideal_for')
