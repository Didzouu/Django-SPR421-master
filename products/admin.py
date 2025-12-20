from django.contrib import admin
from .models import Accident

@admin.register(Accident)
class AccidentAdmin(admin.ModelAdmin):
    list_display = (
        'driver1_name',
        'driver2_name',
        'accident_date',
        'location', 
        'accident_date',
        'status',
        'created_at'
    )

    list_filter = ('status', 'accident_date',)
    search_fields = ('driver1_name', 'driver2_name', 'location')
    ordering = ('-created_at',)