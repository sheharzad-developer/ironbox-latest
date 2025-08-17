from django.contrib import admin
from .models import Coach

@admin.register(Coach)
class CoachAdmin(admin.ModelAdmin):
    list_display = ['name', 'specialization', 'experience_years', 'created_at']
    list_filter = ['experience_years', 'created_at']
    search_fields = ['name', 'specialization']
    readonly_fields = ['created_at']
