from django.urls import path

from .views import ProgressOverviewView, CompleteLessonView, StatisticsView

urlpatterns = [
    path("", ProgressOverviewView.as_view(), name="progress-overview"),
    path("lessons/<int:lesson_id>/complete/", CompleteLessonView.as_view(), name="lesson-complete"),
    path("statistics/", StatisticsView.as_view(), name="progress-statistics"),
]
