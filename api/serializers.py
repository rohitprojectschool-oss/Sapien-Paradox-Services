from rest_framework import serializers

from .models import Lead


class LeadSerializer(serializers.ModelSerializer):
    class Meta:
        model = Lead
        fields = ["id", "full_name", "email", "book_id", "book_title", "pace", "notes", "created_at"]
        read_only_fields = ["id", "created_at"]
