from django.conf import settings
from django.db import models
from apps.customers.models import Customer
from apps.technicians.models import Technician, ServiceType


class Job(models.Model):
    class Status(models.TextChoices):
        SCHEDULED = 'SCHEDULED', 'Scheduled'
        ASSIGNED = 'ASSIGNED', 'Assigned'
        IN_PROGRESS = 'IN_PROGRESS', 'In progress'
        COMPLETED = 'COMPLETED', 'Completed'
        CANCELLED = 'CANCELLED', 'Cancelled'

    customer = models.ForeignKey(Customer, on_delete=models.PROTECT, related_name='jobs')
    service_type = models.ForeignKey(ServiceType, on_delete=models.PROTECT, related_name='jobs')
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.SCHEDULED)

    scheduled_date = models.DateField()
    scheduled_time_start = models.TimeField()
    scheduled_time_end = models.TimeField()

    cancelled_reason = models.TextField(blank=True)
    cancelled_at = models.DateTimeField(null=True, blank=True)

    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, related_name='jobs_created'
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Job #{self.pk} — {self.customer.name} ({self.get_status_display()})"