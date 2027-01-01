from django.contrib import admin

from .models import Complaint


@admin.register(Complaint)
class ComplaintAdmin(admin.ModelAdmin):
    list_display = ("title", "submitted_by", "status", "created_at")
    list_filter = ("status",)
    search_fields = ("title", "description")
