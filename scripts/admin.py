from django.contrib import admin
from .models import Script

@admin.register(Script)
class ScriptAdmin(admin.ModelAdmin):
    list_display = ('name', 'author', 'publisher', 'player_count', 'duration', 'average_rating', 'price')
    list_filter = ('difficulty',)
    search_fields = ('name', 'author', 'publisher')
