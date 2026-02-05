from django.contrib import admin # type: ignore
from .models import Event

@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'owner', 'date', 'location', 'created_at')
    list_display_links = ('id', 'title')
    list_filter = ('date', 'owner', 'created_at')
    search_fields = ('title', 'description', 'location', 'owner__username')
    ordering = ('-created_at',)