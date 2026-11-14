from django.contrib import admin
from django.utils.html import format_html
from .models import Category, Product


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'product_count', 'display_order', 'is_active')
    list_editable = ('display_order', 'is_active')
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ('name', 'description')
    ordering = ('display_order', 'name')

    def product_count(self, obj):
        return obj.products.count()
    product_count.short_description = "Products"


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('image_thumbnail', 'name', 'category', 'colour', 'thickness', 'availability_status', 'is_featured', 'is_demonstration', 'updated_at')
    list_filter = ('category', 'availability_status', 'is_featured', 'is_demonstration')
    list_editable = ('availability_status', 'is_featured')
    search_fields = ('name', 'colour', 'finish', 'description')
    prepopulated_fields = {'slug': ('name',)}
    readonly_fields = ('image_preview', 'created_at', 'updated_at')
    
    fieldsets = (
        ("Basic Information", {
            'fields': ('name', 'slug', 'category', 'is_featured', 'is_demonstration')
        }),
        ("Imagery", {
            'fields': ('image', 'image_preview', 'additional_image')
        }),
        ("Technical Specifications", {
            'fields': ('colour', 'finish', 'available_dimensions', 'thickness')
        }),
        ("Commercial & Availability", {
            'fields': ('price', 'availability_status')
        }),
        ("Detailed Description", {
            'fields': ('description',)
        }),
        ("Metadata", {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

    def image_thumbnail(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="width: 55px; height: 55px; object-fit: cover; border-radius: 4px; border: 1px solid #444;" />', obj.image.url)
        return "No Image"
    image_thumbnail.short_description = "Thumb"

    def image_preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="max-width: 320px; max-height: 220px; border-radius: 6px; border: 1px solid #333;" />', obj.image.url)
        return "Upload an image to see preview"
    image_preview.short_description = "Image Preview"
