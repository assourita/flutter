from django.db.models import Count, Q
from django.utils import timezone
from rest_framework import permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView

from courses.models import Module
from exercises.models import ExerciseAttempt
from lessons.models import Lesson
from quizzes.models import QuizAttempt
from .models import LessonProgress
from .serializers import LessonProgressSerializer
from .services import resume_lesson_for_user


class ProgressOverviewView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        entries = LessonProgress.objects.filter(user=request.user).select_related(
            "lesson", "lesson__module"
        )
        resume = resume_lesson_for_user(request.user)
        return Response(
            {
                "entries": LessonProgressSerializer(entries, many=True).data,
                "last_lesson_id": resume.id if resume else None,
                "resume_lesson": (
                    {
                        "id": resume.id,
                        "title": resume.title,
                        "order": resume.order,
                        "module_id": resume.module_id,
                        "module_title": resume.module.title,
                        "module_order": resume.module.order,
                    }
                    if resume
                    else None
                ),
            }
        )


class CompleteLessonView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, lesson_id: int):
        try:
            lesson = Lesson.objects.get(pk=lesson_id, is_published=True)
        except Lesson.DoesNotExist:
            return Response({"detail": "Leçon introuvable."}, status=status.HTTP_404_NOT_FOUND)

        progress, _ = LessonProgress.objects.get_or_create(
            user=request.user,
            lesson=lesson,
            defaults={"status": LessonProgress.Status.IN_PROGRESS},
        )
        progress.status = LessonProgress.Status.COMPLETED
        progress.completion_date = timezone.now()
        progress.save(update_fields=["status", "completion_date", "updated_at"])
        return Response(LessonProgressSerializer(progress).data)


class StatisticsView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        entries = LessonProgress.objects.filter(user=request.user)
        completed = entries.filter(status=LessonProgress.Status.COMPLETED).count()
        in_progress = entries.filter(status=LessonProgress.Status.IN_PROGRESS).count()
        to_review = entries.filter(status=LessonProgress.Status.TO_REVIEW).count()
        total_lessons = Lesson.objects.filter(is_published=True).count()
        study_seconds = sum(entries.values_list("study_seconds", flat=True))

        modules = Module.objects.annotate(
            lessons_total=Count("lessons", filter=Q(lessons__is_published=True)),
        ).order_by("order")

        completed_by_module = {
            row["lesson__module_id"]: row["total"]
            for row in entries.filter(status=LessonProgress.Status.COMPLETED)
            .values("lesson__module_id")
            .annotate(total=Count("id"))
        }

        module_progress = []
        for module in modules:
            done = completed_by_module.get(module.id, 0)
            total = module.lessons_total or 0
            percent = round((done / total) * 100) if total else 0
            module_progress.append(
                {
                    "id": module.id,
                    "order": module.order,
                    "title": module.title,
                    "level": module.level,
                    "lessons_total": total,
                    "lessons_completed": done,
                    "percent": percent,
                }
            )

        exercise_attempts = ExerciseAttempt.objects.filter(user=request.user)
        passed_exercises = exercise_attempts.filter(passed=True).count()
        exercise_success = (
            round((passed_exercises / exercise_attempts.count()) * 100)
            if exercise_attempts.exists()
            else 0
        )

        quiz_attempts = QuizAttempt.objects.filter(user=request.user).exclude(completed_at=None)
        avg_quiz = 0.0
        if quiz_attempts.exists():
            ratios = [
                (attempt.score / attempt.max_score) * 100
                for attempt in quiz_attempts
                if attempt.max_score
            ]
            avg_quiz = round(sum(ratios) / len(ratios), 1) if ratios else 0.0

        resume = resume_lesson_for_user(request.user)
        recent = entries.select_related("lesson", "lesson__module").order_by("-updated_at")[:5]

        return Response(
            {
                "total_lessons": total_lessons,
                "completed_lessons": completed,
                "in_progress_lessons": in_progress,
                "to_review_lessons": to_review,
                "completion_rate": round((completed / total_lessons) * 100, 1) if total_lessons else 0,
                "study_seconds": study_seconds,
                "exam_date": "2026-12-14",
                "exam_goal": "Réussir l'examen Flutter",
                "modules_count": modules.count(),
                "exercise_success_rate": exercise_success,
                "average_quiz_score": avg_quiz,
                "module_progress": module_progress,
                "resume_lesson": (
                    {
                        "id": resume.id,
                        "title": resume.title,
                        "order": resume.order,
                        "module_id": resume.module_id,
                        "module_title": resume.module.title,
                        "module_order": resume.module.order,
                        "percent": next(
                            (
                                item["percent"]
                                for item in module_progress
                                if item["id"] == resume.module_id
                            ),
                            0,
                        ),
                    }
                    if resume
                    else None
                ),
                "recent_activity": [
                    {
                        "id": item.id,
                        "type": "lesson",
                        "title": item.lesson.title,
                        "module_title": item.lesson.module.title,
                        "status": item.status,
                        "updated_at": item.updated_at,
                    }
                    for item in recent
                ],
            }
        )
