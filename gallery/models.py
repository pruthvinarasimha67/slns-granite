from django.db import models
from django.utils.text import slugify


class GalleryCategory(models.Model):
    name = models.CharField(max_length=100, unique=True, help_text="e.g. Granite Slabs, Granite Textures, Manufacturing, Finished Products, Projects")
    slug = models.SlugField(max_length=120, unique=True, blank=True)
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        verbose_name = "Gallery Category"
        verbose_name_plural = "Gallery Categories"
        ordering = ['display_order', 'name']

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)


class GalleryItem(models.Model):
    title = models.CharField(max_length=200, help_text="Title or caption of the photograph")
    category = models.ForeignKey(GalleryCategory, on_delete=models.CASCADE, related_name='items')
    image = models.ImageField(upload_to='gallery/', help_text="High-resolution image")
    caption = models.CharField(max_length=300, blank=True, help_text="Short description of stone or process shown")
    is_featured = models.BooleanField(default=False, help_text="Show in homepage gallery preview")
    display_order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Gallery Image"
        verbose_name_plural = "Gallery Images"
        ordering = ['display_order', '-created_at']

    def __str__(self):
        return f"{self.title} ({self.category.name})"
