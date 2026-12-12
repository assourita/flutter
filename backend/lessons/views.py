from django.db.models import Prefetch
from rest_framework import generics, permissions

from quizzes.models import Question

from .models import Lesson
from .serializers import LessonSerializer


class LessonListView(generics.ListAPIView):
    queryset = (
        Lesson.objects.filter(is_published=True)
        .select_related("module")
        .prefetch_related(
            "exercises",
            Prefetch("quizzes__questions", queryset=Question.objects.order_by("order")),
        )
    )
    serializer_class = LessonSerializer
    permission_classes = [permissions.IsAuthenticated]
    filterset_fields = ["module"]

    def get_queryset(self):
        qs = super().get_queryset()
        module_id = self.request.query_params.get("module")
        if module_id:
            qs = qs.filter(module_id=module_id)
        return qs


class LessonDetailView(generics.RetrieveAPIView):
    queryset = (
        Lesson.objects.filter(is_published=True)
        .select_related("module")
        .prefetch_related(
            "exercises",
            Prefetch("quizzes__questions", queryset=Question.objects.order_by("order")),
        )
    )
    serializer_class = LessonSerializer
    permission_classes = [permissions.IsAuthenticated]
