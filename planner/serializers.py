from rest_framework import serializers
from .models import Goal, DailyTask

from datetime import date


class GoalSerializer(serializers.ModelSerializer):

    class Meta:
        model = Goal
        fields = "__all__"
        read_only_fields = ["user", "created_at"]

    def validate_title(self, value):

        if len(value) < 5:
            raise serializers.ValidationError(
                "Title must be at least 5 characters."
            )

        return value

    def validate(self, data):

        if data["target_date"] < date.today():
            raise serializers.ValidationError(
                "Target date cannot be in the past."
            )

        return data

class DailyTaskSerializer(serializers.ModelSerializer):

    class Meta:
        model = DailyTask
        fields = "__all__"

    def validate_goal(self, goal):
        request = self.context["request"]

        if goal.user != request.user:
            raise serializers.ValidationError(
                "You can only add tasks to your own goals."
            )

        return goal