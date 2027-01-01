from django.contrib import admin

from .models import MaintenanceRequest


@admin.register(MaintenanceRequest)
class MaintenanceRequestAdmin(admin.ModelAdmin):
    list_display = ("location", "requested_by", "status", "created_at")
    list_filter = ("status",)
    search_fields = ("location", "problem")
