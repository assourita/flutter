from rest_framework import serializers

from .models import Exercise, ExerciseAttempt


class ExerciseSerializer(serializers.ModelSerializer):
    lesson_title = serializers.CharField(source="lesson.title", read_only=True)

    class Meta:
        model = Exercise
        fields = [
            "id",
            "lesson",
            "lesson_title",
            "title",
            "statement",
            "objective",
            "instructions",
            "example",
            "constraints",
            "starter_code",
            "difficulty",
            "exercise_type",
            "expected_behavior",
            "hints",
            "order",
            "is_guided",
        ]


class ExerciseAttemptSerializer(serializers.ModelSerializer):
    class Meta:
        model = ExerciseAttempt
        fields = [
            "id",
            "exercise",
            "submitted_code",
            "result",
            "score",
            "passed",
            "feedback",
            "created_at",
        ]
        read_only_fields = ["result", "score", "passed", "feedback", "created_at"]
