from rest_framework import permissions
from rest_framework.response import Response
from rest_framework.views import APIView

from exercises.models import ExerciseAttempt
from progress.models import LessonProgress
from quizzes.models import QuizAttempt


class AnalyticsSummaryView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        progress = LessonProgress.objects.filter(user=request.user)
        quiz_attempts = QuizAttempt.objects.filter(user=request.user)
        exercise_attempts = ExerciseAttempt.objects.filter(user=request.user)

        avg_quiz = 0.0
        completed_quizzes = quiz_attempts.exclude(completed_at=None)
        if completed_quizzes.exists():
            ratios = []
            for attempt in completed_quizzes:
                if attempt.max_score:
                    ratios.append((attempt.score / attempt.max_score) * 100)
            avg_quiz = round(sum(ratios) / len(ratios), 1) if ratios else 0.0

        return Response(
            {
                "completed_lessons": progress.filter(status=LessonProgress.Status.COMPLETED).count(),
                "exercise_attempts": exercise_attempts.count(),
                "passed_exercises": exercise_attempts.filter(passed=True).count(),
                "quiz_attempts": completed_quizzes.count(),
                "average_quiz_score": avg_quiz,
                "study_seconds": sum(progress.values_list("study_seconds", flat=True)),
            }
        )
