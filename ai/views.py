from rest_framework.views import APIView
from rest_framework.response import Response

from .serializers import StudyPlanSerializer
from .services import generate_plan


class StudyPlanAPIView(APIView):

    def post(self, request):

        serializer = StudyPlanSerializer(
            data=request.data
        )

        serializer.is_valid(
            raise_exception=True
        )

        plan = generate_plan(
            serializer.validated_data
        )

        return Response(plan)