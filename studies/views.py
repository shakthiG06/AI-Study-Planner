from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from .models import Subject, Chapter
from .serializers import SubjectSerializer, ChapterSerializer


class SubjectViewSet(viewsets.ModelViewSet):

    serializer_class = SubjectSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Subject.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class ChapterViewSet(viewsets.ModelViewSet):

    serializer_class = ChapterSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Chapter.objects.filter(
            subject__user=self.request.user
        )

    def perform_create(self, serializer):
        serializer.save()