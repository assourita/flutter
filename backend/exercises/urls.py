from django.urls import path

from .views import ExerciseDetailView, ExerciseListView, ExerciseSubmitView

urlpatterns = [
    path("", ExerciseListView.as_view(), name="exercise-list"),
    path("<int:pk>/", ExerciseDetailView.as_view(), name="exercise-detail"),
    path("<int:pk>/submit/", ExerciseSubmitView.as_view(), name="exercise-submit"),
]
