from django.utils import timezone
from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Question, Quiz, QuizAttempt
from .serializers import QuizAttemptSerializer, QuizSerializer


class QuizListView(generics.ListAPIView):
    queryset = Quiz.objects.prefetch_related("questions")
    serializer_class = QuizSerializer
    permission_classes = [permissions.IsAuthenticated]


class QuizDetailView(generics.RetrieveAPIView):
    queryset = Quiz.objects.prefetch_related("questions")
    serializer_class = QuizSerializer
    permission_classes = [permissions.IsAuthenticated]


class QuizSubmitView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, pk: int):
        try:
            quiz = Quiz.objects.prefetch_related("questions").get(pk=pk)
        except Quiz.DoesNotExist:
            return Response({"detail": "Quiz introuvable."}, status=status.HTTP_404_NOT_FOUND)

        answers = request.data.get("answers") or {}
        score = 0
        max_score = 0
        details = []

        for question in quiz.questions.all():
            max_score += question.points
            raw = answers.get(str(question.id), answers.get(question.id))
            correct = question.correct_answer.get("value")
            is_correct = raw == correct
            if is_correct:
                score += question.points
            details.append(
                {
                    "question_id": question.id,
                    "correct": is_correct,
                    "explanation": question.explanation,
                    "expected": correct,
                    "given": raw,
                }
            )

        attempt = QuizAttempt.objects.create(
            user=request.user,
            quiz=quiz,
            answers=answers,
            score=score,
            max_score=max_score,
            completed_at=timezone.now(),
        )
        payload = QuizAttemptSerializer(attempt).data
        payload["details"] = details
        payload["percentage"] = round((score / max_score) * 100, 1) if max_score else 0
        return Response(payload, status=status.HTTP_201_CREATED)
