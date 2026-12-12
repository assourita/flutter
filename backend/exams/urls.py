from django.urls import path

from .views import (
    ExamAttemptListView,
    ExamDetailView,
    ExamListView,
    ExamStartView,
    ExamSubmitView,
)

urlpatterns = [
    path("", ExamListView.as_view(), name="exam-list"),
    path("attempts/", ExamAttemptListView.as_view(), name="exam-attempts"),
    path("<int:pk>/", ExamDetailView.as_view(), name="exam-detail"),
    path("<int:pk>/start/", ExamStartView.as_view(), name="exam-start"),
    path("<int:pk>/submit/", ExamSubmitView.as_view(), name="exam-submit"),
]
