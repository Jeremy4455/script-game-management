from django.contrib import admin
from .models import Room, SessionRecord, ScriptReview, Booking

@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):
    list_display = ('name', 'capacity', 'status')

@admin.register(SessionRecord)
class SessionRecordAdmin(admin.ModelAdmin):
    list_display = ('script', 'dm', 'room', 'start_time', 'end_time', 'status')
    list_filter = ('status', 'dm')
    date_hierarchy = 'start_time'

@admin.register(ScriptReview)
class ScriptReviewAdmin(admin.ModelAdmin):
    list_display = ('script', 'player', 'rating', 'created_at')
    list_filter = ('rating',)

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('player', 'script', 'booking_time', 'deposit', 'status')
    list_filter = ('status',)
