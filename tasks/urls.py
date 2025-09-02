from rest_framework import routers

from . import views


router = routers.SimpleRouter()
router.register(r"", views.Task, basename="task")
urlpatterns = router.urls
