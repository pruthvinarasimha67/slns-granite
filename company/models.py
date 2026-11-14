from django.db import models


class ProcessStep(models.Model):
    step_number = models.PositiveSmallIntegerField(unique=True, help_text="e.g. 1, 2, 3...")
    title = models.CharField(max_length=150, help_text="Step name (e.g. Raw Block Selection, Gangsaw Slab Cutting)")
    subtitle = models.CharField(max_length=200, blank=True, help_text="Brief technical highlight")
    description = models.TextField(help_text="Detailed description of this manufacturing stage")
    key_points = models.TextField(
        blank=True,
        help_text="Enter key technical points, one per line (e.g. 'Diamond wire precision', 'Even thickness calibration')"
    )
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name = "Manufacturing Process Step"
        verbose_name_plural = "Manufacturing Process Steps"
        ordering = ['step_number']

    def __str__(self):
        return f"Step {self.step_number}: {self.title}"

    def get_points_list(self):
        if not self.key_points:
            return []
        return [pt.strip() for pt in self.key_points.splitlines() if pt.strip()]


class FinishingCapability(models.Model):
    name = models.CharField(max_length=100, help_text="e.g. High-Gloss Polished, Flamed, Honed Matte, Leathered / Lapato")
    description = models.TextField(help_text="Visual appearance, texture feel, and ideal application")
    ideal_for = models.CharField(max_length=200, help_text="e.g. Countertops, Wall Cladding, Outdoor Paving, Flooring")
    display_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name = "Finishing Capability"
        verbose_name_plural = "Finishing Capabilities"
        ordering = ['display_order', 'name']

    def __str__(self):
        return self.name
