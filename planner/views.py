from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.decorators import action

from studies.models import Subject, Chapter
from .models import Goal, DailyTask
from .pagination import TaskPagination
from .serializers import GoalSerializer, DailyTaskSerializer


class GoalViewSet(viewsets.ModelViewSet):

    serializer_class = GoalSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Goal.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

@action(detail=True, methods=["get"])
def progress(self, request, pk=None):

    goal = self.get_object()

    total_tasks = goal.tasks.count()

    completed_tasks = goal.tasks.filter(
        is_completed=True
    ).count()

    pending_tasks = total_tasks - completed_tasks

    if total_tasks > 0:
        percentage = round(
            (completed_tasks / total_tasks) * 100,
            2
        )
    else:
        percentage = 0

    return Response({

        "goal": goal.title,

        "total_tasks": total_tasks,

        "completed_tasks": completed_tasks,

        "pending_tasks": pending_tasks,

        "progress": percentage

    })

class DailyTaskViewSet(viewsets.ModelViewSet):

    serializer_class = DailyTaskSerializer
    permission_classes = [IsAuthenticated]
    pagination_class = TaskPagination

    # Search
    search_fields = ["title"]

    # Filter
    filterset_fields = [
        "priority",
        "is_completed",
    ]

    # Ordering
    ordering_fields = [
        "due_date",
        "created_at",
    ]

    def get_queryset(self):
        return DailyTask.objects.filter(
            goal__user=self.request.user
        )

    def perform_create(self, serializer):
        serializer.save()

@action(detail=True, methods=["post"])
def complete(self, request, pk=None):

    task = self.get_object()

    task.is_completed = True
    task.save()

    return Response({
        "message": "Task marked as completed."
    })

@action(detail=True, methods=["post"])
def pending(self, request, pk=None):

    task = self.get_object()

    task.is_completed = False

    task.save()

    return Response({
        "message":"Task marked as pending."
    })

@action(detail=False, methods=["get"])
def completed(self, request):

    tasks = self.get_queryset().filter(
        is_completed=True
    )

    serializer = self.get_serializer(
        tasks,
        many=True
    )

    return Response(serializer.data)

class DashboardView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        return Response({
            "message": "Dashboard Working!"
        })