from django.contrib import admin
from django.utils.html import format_html
from .models import GalleryCategory, GalleryItem


@admin.register(GalleryCategory)
class GalleryCategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'item_count', 'display_order')
    list_editable = ('display_order',)
    prepopulated_fields = {'slug': ('name',)}
    ordering = ('display_order', 'name')

    def item_count(self, obj):
        return obj.items.count()
    item_count.short_description = "Photos"


@admin.register(GalleryItem)
class GalleryItemAdmin(admin.ModelAdmin):
    list_display = ('image_thumbnail', 'title', 'category', 'is_featured', 'display_order', 'created_at')
    list_filter = ('category', 'is_featured')
    list_editable = ('is_featured', 'display_order')
    search_fields = ('title', 'caption')
    readonly_fields = ('image_preview', 'created_at')

    def image_thumbnail(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="width: 60px; height: 45px; object-fit: cover; border-radius: 4px; border: 1px solid #444;" />', obj.image.url)
        return "No Image"
    image_thumbnail.short_description = "Preview"

    def image_preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="max-width: 320px; max-height: 220px; border-radius: 6px; border: 1px solid #333;" />', obj.image.url)
        return "Upload an image to see preview"
    image_preview.short_description = "Full Preview"
