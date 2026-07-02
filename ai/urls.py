from django.urls import path

from .views import StudyPlanAPIView

urlpatterns = [

    path(
        "study-plan/",
        StudyPlanAPIView.as_view(),
        name="study-plan"
    ),

]