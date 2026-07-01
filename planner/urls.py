from django.urls import path
from rest_framework.routers import DefaultRouter
from .views import GoalViewSet, DailyTaskViewSet, DashboardView

router = DefaultRouter()

router.register(r"goals", GoalViewSet, basename="goal")
router.register(r"tasks", DailyTaskViewSet, basename="tasks")

urlpatterns = router.urls + [
    path("dashboard/", DashboardView.as_view(), name="dashboard"),
]