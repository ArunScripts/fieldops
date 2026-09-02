from django.conf import settings
from django.db import models


class ServiceType(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name


class Technician(models.Model):
    class Status(models.TextChoices):
        AVAILABLE = 'AVAILABLE', 'Available'
        BUSY = 'BUSY', 'Busy'
        OFF_DUTY = 'OFF_DUTY', 'Off duty'

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='technician_profile',
    )
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.AVAILABLE)
    skills = models.ManyToManyField(ServiceType, related_name='technicians', blank=True)

    def __str__(self):
        return self.user.username if self.user else f"Technician #{self.pk}"