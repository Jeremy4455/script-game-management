from rest_framework import serializers
from .models import Room, SessionRecord, ScriptReview, Booking
from users.serializers import DMEmployeeSerializer, PlayerSerializer
from scripts.serializers import ScriptBriefSerializer


class RoomSerializer(serializers.ModelSerializer):
    class Meta:
        model = Room
        fields = ['id', 'name', 'capacity', 'status', 'facilities']


class SessionRecordSerializer(serializers.ModelSerializer):
    dm_detail = DMEmployeeSerializer(source='dm', read_only=True)
    room_detail = RoomSerializer(source='room', read_only=True)
    script_detail = ScriptBriefSerializer(source='script', read_only=True)
    current_player_count = serializers.SerializerMethodField()

    class Meta:
        model = SessionRecord
        fields = [
            'id', 'start_time', 'end_time', 'dm', 'dm_detail',
            'room', 'room_detail', 'script', 'script_detail',
            'players', 'cost', 'feedback', 'status', 'current_player_count',
            'created_at'
        ]
        read_only_fields = ['created_at']

    def get_current_player_count(self, obj):
        return obj.current_player_count()


class SessionRecordCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = SessionRecord
        fields = ['dm', 'room', 'script', 'start_time', 'end_time', 'cost']


class ScriptReviewSerializer(serializers.ModelSerializer):
    player_name = serializers.CharField(source='player.nickname', read_only=True)

    class Meta:
        model = ScriptReview
        fields = ['id', 'script', 'player', 'player_name', 'rating', 'comment', 'created_at']
        read_only_fields = ['created_at']


class BookingSerializer(serializers.ModelSerializer):
    script_name = serializers.CharField(source='script.name', read_only=True)

    class Meta:
        model = Booking
        fields = [
            'id', 'player', 'script', 'script_name', 'room', 'dm',
            'booking_time', 'deposit', 'status', 'created_at'
        ]
        read_only_fields = ['created_at']
