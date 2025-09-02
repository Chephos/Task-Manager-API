from rest_framework.viewsets import GenericViewSet
from rest_framework import mixins
from rest_framework.permissions import IsAuthenticated

from . import workers, serializers


class Task(
    mixins.CreateModelMixin,
    mixins.RetrieveModelMixin,
    mixins.UpdateModelMixin,
    mixins.DestroyModelMixin,
    mixins.ListModelMixin,
    GenericViewSet,
):

    permission_classes = [IsAuthenticated]
    serializer_class = serializers.TaskCreate

    def get_queryset(self):
        if self.request.query_params.get("completed"):
            return workers.Task.get_completed_tasks(user=self.request.user)
        return workers.Task.get_user_tasks(user=self.request.user)

    def get_serializer_class(self):
        if self.action in ["update", "partial_update"]:
            return serializers.TaskUpdate
        elif self.action == "list":
            return serializers.TaskList
        elif self.action == "retrieve":
            return serializers.TaskDetail
        return super().get_serializer_class()

    def perform_create(self, serializer):
        workers.Task.create_task(user=self.request.user, **serializer.validated_data)

    def perform_update(self, serializer):
        workers.Task.update_task(serializer.instance, **serializer.validated_data)
