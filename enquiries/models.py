from django.db import models


class Enquiry(models.Model):
    class EnquiryStatus(models.TextChoices):
        NEW = 'NEW', 'New Lead'
        CONTACTED = 'CONTACTED', 'Contacted / Follow-up'
        IN_PROGRESS = 'IN_PROGRESS', 'Quotation / Discussion'
        COMPLETED = 'COMPLETED', 'Order Confirmed / Closed'
        ARCHIVED = 'ARCHIVED', 'Archived'

    name = models.CharField(max_length=150, help_text="Customer or business contact name")
    phone = models.CharField(max_length=30, help_text="Mobile or WhatsApp contact number")
    email = models.EmailField(blank=True, help_text="Email address (optional)")
    product_interested = models.CharField(
        max_length=200,
        blank=True,
        help_text="Name of the granite variety or general enquiry"
    )
    quantity = models.CharField(
        max_length=150,
        blank=True,
        help_text="Required quantity or area (e.g., 500 sq ft, 2 truckloads, cut-to-size)"
    )
    message = models.TextField(help_text="Project requirements, finish preference, or delivery destination")
    status = models.CharField(
        max_length=20,
        choices=EnquiryStatus.choices,
        default=EnquiryStatus.NEW
    )
    admin_notes = models.TextField(
        blank=True,
        help_text="Internal notes regarding calls, quotations provided, or deal status"
    )
    ip_address = models.GenericIPAddressField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Customer Enquiry"
        verbose_name_plural = "Customer Enquiries"
        ordering = ['-created_at']

    def __str__(self):
        prod = f" - {self.product_interested}" if self.product_interested else ""
        return f"{self.name} ({self.phone}){prod} [{self.get_status_display()}]"
