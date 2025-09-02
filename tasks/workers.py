from . import models

from users import models as user_models
from django.conf import settings


class Task:

    @staticmethod
    def get_user_tasks(user: user_models.User):
        tasks = models.Task.objects.filter(created_by=user)
        return tasks

    @staticmethod
    def get_completed_tasks(user: user_models.User):
        completed_tasks = models.Task.objects.filter(created_by=user, is_completed=True)
        return completed_tasks

    @staticmethod
    def create_task(user: user_models.User, **task_data) -> models.Task:
        for field in task_data.keys():
            if not hasattr(models.Task, field):
                raise ValueError(f"Invalid field: {field}")
        task = models.Task.objects.create(created_by=user, **task_data)
        return task

    @staticmethod
    def get_task_by_id(user: user_models.User, task_id: int) -> models.Task | None:
        task = models.Task.objects.filter(id=task_id, created_by=user).first()
        return task

    @staticmethod
    def update_task(task: models.Task, **task_data) -> models.Task:

        for field, value in task_data.items():
            if hasattr(models.Task, field) and field in settings.EDITABLE_TASK_FIELDS:
                setattr(task, field, value)
            else:
                raise ValueError(f"Invalid field: {field}")

        task.save()
        return task
