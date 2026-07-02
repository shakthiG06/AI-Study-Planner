from rest_framework import serializers


class StudyPlanSerializer(serializers.Serializer):

    exam_date = serializers.DateField()

    study_hours = serializers.IntegerField()

    subjects = serializers.ListField(
        child=serializers.CharField()
    )