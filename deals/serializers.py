from rest_framework import serializers
from .models import Deal


class DealSerializer(serializers.ModelSerializer):
    process_name = serializers.CharField(source='process.name', read_only=True)
    client_email = serializers.CharField(source='client.email', read_only=True)

    class Meta:
        model = Deal
        fields = ['id', 'title', 'amount', 'created_at', 'process', 'process_name', 'client', 'client_email']