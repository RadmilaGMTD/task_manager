from rest_framework import serializers
from .models import Task


class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = ["uuid", "title", "description", "status", "created_at", "updated_at"]
        read_only_fields = ["uuid", "created_at", "updated_at"]
