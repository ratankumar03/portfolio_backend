from rest_framework import serializers
from .models import ContactMessage, VisitorLog

class ContactMessageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContactMessage
        fields = ['id', 'name', 'email', 'subject', 'message', 'created_at']
        read_only_fields = ['id', 'created_at']


class VisitorLogSerializer(serializers.ModelSerializer):
    class Meta:
        model = VisitorLog
        fields = ['id', 'ip_address', 'user_agent', 'visited_at', 'page_visited']
        read_only_fields = ['id', 'visited_at']


class PortfolioDataSerializer(serializers.Serializer):
    """Serializer for portfolio static data"""
    section = serializers.CharField()
    data = serializers.JSONField()
