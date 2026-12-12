from rest_framework import serializers

from .models import Exam, ExamAttempt


class ExamSerializer(serializers.ModelSerializer):
    questions_count = serializers.SerializerMethodField()
    preview_questions = serializers.SerializerMethodField()

    class Meta:
        model = Exam
        fields = [
            "id",
            "title",
            "description",
            "duration_minutes",
            "total_score",
            "skills",
            "questions_count",
            "preview_questions",
            "is_published",
            "created_at",
        ]

    def get_questions_count(self, obj):
        return len(obj.questions or [])

    def get_preview_questions(self, obj):
        # Never expose answers in list/detail.
        safe = []
        for question in obj.questions or []:
            safe.append(
                {
                    "id": question.get("id"),
                    "type": question.get("type"),
                    "points": question.get("points", 1),
                    "statement": question.get("statement"),
                    "skill": question.get("skill"),
                }
            )
        return safe


class ExamAttemptSerializer(serializers.ModelSerializer):
    exam_title = serializers.CharField(source="exam.title", read_only=True)

    class Meta:
        model = ExamAttempt
        fields = [
            "id",
            "exam",
            "exam_title",
            "answers",
            "score",
            "percentage",
            "analysis",
            "started_at",
            "completed_at",
        ]
