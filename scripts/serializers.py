from rest_framework import serializers
from .models import Script


class ScriptSerializer(serializers.ModelSerializer):
    class Meta:
        model = Script
        fields = [
            'id', 'name', 'author', 'publisher', 'tags', 'player_count',
            'duration', 'description', 'average_rating', 'price', 'difficulty',
            'stock', 'created_at'
        ]
        read_only_fields = ['created_at']


class ScriptBriefSerializer(serializers.ModelSerializer):
    """简要信息（列表页用）"""
    class Meta:
        model = Script
        fields = ['id', 'name', 'tags', 'player_count', 'duration', 'average_rating', 'price', 'difficulty']
