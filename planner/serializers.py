from rest_framework import serializers
from .models import Goal, DailyTask

class GoalSerializer(serializers.ModelSerializer):

    class Meta:
        model = Goal
        fields = "__all__"
        read_only_fields = ["user", "created_at"]

class DailyTaskSerializer(serializers.ModelSerializer):

    class Meta:
        model = DailyTask
        fields = "__all__"