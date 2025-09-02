from django.utils import timezone

from rest_framework import serializers

from . import choices, models


class TaskCreate(serializers.Serializer):
    title = serializers.CharField(max_length=255)
    description = serializers.CharField(required=False, allow_blank=True)
    due_date = serializers.DateTimeField(required=False, allow_null=True)
    priority = serializers.ChoiceField(
        choices=choices.Priority.choices, default=choices.Priority.low
    )


class TaskUpdate(serializers.Serializer):
    title = serializers.CharField(max_length=255, required=False)
    description = serializers.CharField(required=False)
    due_date = serializers.DateTimeField(required=False)
    priority = serializers.ChoiceField(
        choices=choices.Priority.choices, default=choices.Priority.low, required=False
    )
    is_completed = serializers.BooleanField(required=False)


class TaskList(serializers.ModelSerializer):
    class Meta:
        model = models.Task
        fields = [
            "id",
            "title",
            "description",
            "priority",
            "due_date",
            "is_completed",
        ]
        read_only_fields = fields


class TaskDetail(serializers.ModelSerializer):
    class Meta:
        model = models.Task
        fields = [
            "title",
            "description",
            "priority",
            "due_date",
            "is_completed",
            "created",
            "updated",
        ]
        read_only_fields = fields
