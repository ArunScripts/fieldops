from django.contrib import admin
from .models import Job, JobAssignment

admin.site.register(Job)
admin.site.register(JobAssignment)