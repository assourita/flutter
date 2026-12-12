from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView

from .grading import evaluate_exercise
from .models import Exercise, ExerciseAttempt
from .serializers import ExerciseAttemptSerializer, ExerciseSerializer


class ExerciseListView(generics.ListAPIView):
    queryset = Exercise.objects.select_related("lesson")
    serializer_class = ExerciseSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        qs = super().get_queryset()
        lesson_id = self.request.query_params.get("lesson")
        difficulty = self.request.query_params.get("difficulty")
        if lesson_id:
            qs = qs.filter(lesson_id=lesson_id)
        if difficulty:
            qs = qs.filter(difficulty=difficulty)
        return qs


class ExerciseDetailView(generics.RetrieveAPIView):
    queryset = Exercise.objects.select_related("lesson")
    serializer_class = ExerciseSerializer
    permission_classes = [permissions.IsAuthenticated]


class ExerciseSubmitView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, pk: int):
        try:
            exercise = Exercise.objects.get(pk=pk)
        except Exercise.DoesNotExist:
            return Response({"detail": "Exercice introuvable."}, status=status.HTTP_404_NOT_FOUND)

        code = (request.data.get("code") or "").strip()
        if not code:
            return Response({"detail": "Code requis."}, status=status.HTTP_400_BAD_REQUEST)

        evaluation = evaluate_exercise(code, exercise.test_cases, exercise.hints)
        attempt = ExerciseAttempt.objects.create(
            user=request.user,
            exercise=exercise,
            submitted_code=code,
            result={
                "status": evaluation["status"],
                "tests": evaluation["tests"],
                "hint": evaluation.get("hint") or "",
            },
            score=evaluation["score"],
            passed=evaluation["passed"],
            feedback=evaluation["feedback"],
        )

        payload = ExerciseAttemptSerializer(attempt).data
        payload["tests"] = evaluation["tests"]
        payload["hint"] = evaluation.get("hint") or ""
        # Reveal correction only after a real attempt.
        payload["correction"] = exercise.correction if evaluation["passed"] or request.data.get("reveal") else ""
        payload["expected_behavior"] = exercise.expected_behavior
        return Response(payload, status=status.HTTP_201_CREATED)
