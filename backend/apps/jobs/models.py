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


class JobAssignment(models.Model):
    job = models.ForeignKey(Job, on_delete=models.CASCADE, related_name='assignments')
    technician = models.ForeignKey(Technician, on_delete=models.PROTECT, related_name='assignments')
    assigned_by = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, related_name='assignments_made'
    )
    assigned_at = models.DateTimeField(auto_now_add=True)
    unassigned_at = models.DateTimeField(null=True, blank=True)
    is_current = models.BooleanField(default=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['job'],
                condition=models.Q(is_current=True),
                name='one_current_assignment_per_job',
            )
        ]

    def __str__(self):
        return f"Job #{self.job_id} → {self.technician} ({'current' if self.is_current else 'past'})"    