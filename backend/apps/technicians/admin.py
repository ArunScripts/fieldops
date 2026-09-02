from django.contrib import admin
from .models import ServiceType, Technician

admin.site.register(ServiceType)
admin.site.register(Technician)