from django.db import models

class Priority(models.TextChoices):
    low = "low", "Low"
    medium = "medium", "Medium"
    high = "high", "High"