from rest_framework import serializers # type: ignore
from .models import Event

class EventSerializer(serializers.ModelSerializer):
    owner_name = serializers.ReadOnlyField(source='owner.username')

    class Meta:
        model = Event
        fields = ['id', 'title', 'description', 'date', 'location', 'owner', 'owner_name', 'created_at']
        read_only_fields = ['owner', 'created_at']