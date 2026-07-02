from rest_framework import serializers
from .models import Subject, Chapter


class ChapterSerializer(serializers.ModelSerializer):
    class Meta:
        model = Chapter
        fields = [
            "id",
            "title",
            "description",
            "is_completed"
        ]


class SubjectSerializer(serializers.ModelSerializer):

    chapters = ChapterSerializer(
        many=True,
        read_only=True
    )

    class Meta:
        model = Subject
        fields = [
            "id",
            "name",
            "description",
            "created_at",
            "chapters",
        ]