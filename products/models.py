from django.db import models
from django.urls import reverse
from django.utils.text import slugify


class Category(models.Model):
    name = models.CharField(max_length=100, unique=True, help_text="Category name (e.g., Black Granite, Grey Granite)")
    slug = models.SlugField(max_length=120, unique=True, blank=True)
    description = models.TextField(blank=True, help_text="Short overview of this granite stone family")
    display_order = models.PositiveIntegerField(default=0, help_text="Sort order for navigation and filters")
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name = "Product Category"
        verbose_name_plural = "Product Categories"
        ordering = ['display_order', 'name']

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return f"{reverse('products:catalogue')}?category={self.slug}"


class Product(models.Model):
    class AvailabilityStatus(models.TextChoices):
        IN_STOCK = 'IN_STOCK', 'Regular Supply / In Stock'
        MADE_TO_ORDER = 'MADE_TO_ORDER', 'Cut-to-Order / Custom Sizing'
        CHECK_AVAILABILITY = 'CHECK_AVAILABILITY', 'Check Batch Availability'

    name = models.CharField(max_length=200, help_text="Full commercial name of the granite (e.g. Absolute Black Granite)")
    slug = models.SlugField(max_length=220, unique=True, blank=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='products')
    image = models.ImageField(upload_to='products/', help_text="Primary slab or high-resolution texture image")
    additional_image = models.ImageField(upload_to='products/details/', blank=True, null=True, help_text="Optional close-up texture or project installation photo")
    
    description = models.TextField(help_text="Detailed description of the stone characteristics, structure, and applications")
    colour = models.CharField(max_length=120, help_text="e.g. Deep Pitch Black, Steel Grey with Mineral Quartz, Ivory White with Burgundy Garnets")
    finish = models.CharField(
        max_length=200,
        default="Polished, Flamed, Honed, Leathered",
        help_text="Available surface treatments (e.g. High Gloss Mirror Polish, Flamed Rough, Honed Matte, Leather/Lapato)"
    )
    available_dimensions = models.CharField(
        max_length=250,
        default="Gangsaw Slabs: 280 x 160 cm up | Cutter Slabs: 180 x 60 cm up | Tiles: 60x60, 60x30 cm",
        help_text="Standard cut dimensions or custom sizes"
    )
    thickness = models.CharField(
        max_length=120,
        default="18mm, 20mm, 30mm & Custom",
        help_text="Standard thicknesses available (e.g. 18mm, 20mm, 30mm, 40mm)"
    )
    price = models.CharField(
        max_length=100,
        blank=True,
        help_text="Optional price indicator or leave blank for 'Price on Request'"
    )
    availability_status = models.CharField(
        max_length=30,
        choices=AvailabilityStatus.choices,
        default=AvailabilityStatus.IN_STOCK
    )
    is_featured = models.BooleanField(default=False, help_text="Display on homepage featured showcase")
    is_demonstration = models.BooleanField(
        default=True,
        help_text="Indicates this entry is demonstration catalog content until verified with actual inventory."
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Granite Product"
        verbose_name_plural = "Granite Products"
        ordering = ['-is_featured', 'name']

    def __str__(self):
        return f"{self.name} ({self.category.name})"

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.name)
            slug = base_slug
            counter = 1
            while Product.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1
            self.slug = slug
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse('products:detail', kwargs={'slug': self.slug})

    @property
    def price_display(self):
        if self.price:
            return self.price
        return "Price on Request"
