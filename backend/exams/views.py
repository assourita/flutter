from django.utils import timezone
from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView

from .grading import grade_exam
from .models import Exam, ExamAttempt
from .serializers import ExamAttemptSerializer, ExamSerializer


class ExamListView(generics.ListAPIView):
    queryset = Exam.objects.filter(is_published=True)
    serializer_class = ExamSerializer
    permission_classes = [permissions.IsAuthenticated]


class ExamDetailView(generics.RetrieveAPIView):
    queryset = Exam.objects.filter(is_published=True)
    serializer_class = ExamSerializer
    permission_classes = [permissions.IsAuthenticated]


class ExamAttemptListView(generics.ListAPIView):
    serializer_class = ExamAttemptSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return ExamAttempt.objects.filter(user=self.request.user).select_related("exam")


class ExamStartView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, pk: int):
        try:
            exam = Exam.objects.get(pk=pk, is_published=True)
        except Exam.DoesNotExist:
            return Response({"detail": "Examen introuvable."}, status=status.HTTP_404_NOT_FOUND)

        attempt = ExamAttempt.objects.create(user=request.user, exam=exam)
        payload = ExamAttemptSerializer(attempt).data
        # Send questions without answers for the player.
        safe_questions = []
        for question in exam.questions or []:
            safe_questions.append(
                {
                    "id": question.get("id"),
                    "type": question.get("type"),
                    "points": question.get("points", 1),
                    "statement": question.get("statement"),
                    "options": question.get("options") or [],
                    "skill": question.get("skill"),
                }
            )
        payload["exam"] = {
            "id": exam.id,
            "title": exam.title,
            "duration_minutes": exam.duration_minutes,
            "total_score": exam.total_score,
            "skills": exam.skills,
            "questions": safe_questions,
        }
        return Response(payload, status=status.HTTP_201_CREATED)


class ExamSubmitView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, pk: int):
        try:
            exam = Exam.objects.get(pk=pk, is_published=True)
        except Exam.DoesNotExist:
            return Response({"detail": "Examen introuvable."}, status=status.HTTP_404_NOT_FOUND)

        answers = request.data.get("answers") or {}
        attempt_id = request.data.get("attempt_id")
        attempt = None
        if attempt_id:
            attempt = ExamAttempt.objects.filter(pk=attempt_id, user=request.user, exam=exam).first()
        if not attempt:
            attempt = ExamAttempt.objects.create(user=request.user, exam=exam)

        graded = grade_exam(exam, answers)
        attempt.answers = answers
        attempt.score = graded["score"]
        attempt.percentage = graded["percentage"]
        attempt.analysis = {
            **graded["analysis"],
            "details": graded["details"],
            "max_score": graded["max_score"],
        }
        attempt.completed_at = timezone.now()
        attempt.save()

        payload = ExamAttemptSerializer(attempt).data
        payload["details"] = graded["details"]
        payload["max_score"] = graded["max_score"]
        return Response(payload)
