from django.contrib import admin
from .models import Vehicle

@admin.register(Vehicle)
class VehicleAdmin(admin.ModelAdmin):
    list_display = ('vehicle_number', 'vehicle_type', 'vehicle_model')
    search_fields = ('vehicle_number', 'vehicle_model')
    list_filter = ('vehicle_type',)