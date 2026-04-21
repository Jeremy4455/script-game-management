from rest_framework import serializers
from .models import StoreManager, DMEmployee, Player


class StoreManagerSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = StoreManager
        fields = ['id', 'username', 'password', 'nickname', 'phone', 'role']

    def create(self, validated_data):
        validated_data['password'] = StoreManager().set_password(validated_data.pop('password'))
        return super().create(validated_data)


class DMEmployeeSerializer(serializers.ModelSerializer):
    class Meta:
        model = DMEmployee
        fields = ['id', 'username', 'password', 'nickname', 'phone', 'specialty', 'performance', 'is_active', 'created_at']
        read_only_fields = ['created_at']


class PlayerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Player
        fields = ['id', 'username', 'password', 'nickname', 'phone', 'points', 'preferences', 'created_at']
        read_only_fields = ['created_at']
