from django.db import models

from utils.constants import BaseModel
from . import choices


class Task(BaseModel):
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    priority = models.CharField(
        max_length=10,
        choices=choices.Priority.choices,
        default=choices.Priority.low,
    )
    is_completed = models.BooleanField(default=False)
    due_date = models.DateTimeField(null=True, blank=True)
    created_by = models.ForeignKey(
        "users.User", on_delete=models.CASCADE, related_name="tasks"
    )
