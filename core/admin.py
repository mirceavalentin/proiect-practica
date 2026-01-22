from django.contrib import admin
from .models import Resource


@admin.register(Resource)
class ResourceAdmin(admin.ModelAdmin):
    list_display = ('title', 'start_date', 'end_date', 'days_remaining', 'owner_email', 'created_at')
    list_filter = ('start_date', 'end_date')
    search_fields = ('title', 'description', 'owner_email')
    ordering = ('end_date',)
