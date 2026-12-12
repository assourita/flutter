from rest_framework import serializers

from exercises.models import Exercise
from quizzes.models import Question, Quiz

from .models import Lesson


class LessonExerciseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Exercise
        fields = [
            "id",
            "title",
            "statement",
            "objective",
            "instructions",
            "example",
            "constraints",
            "starter_code",
            "difficulty",
            "exercise_type",
            "hints",
            "order",
            "is_guided",
        ]


class LessonQuestionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Question
        fields = [
            "id",
            "statement",
            "question_type",
            "options",
            "order",
            "points",
        ]


class LessonQuizSerializer(serializers.ModelSerializer):
    questions = LessonQuestionSerializer(many=True, read_only=True)
    questions_count = serializers.IntegerField(source="questions.count", read_only=True)

    class Meta:
        model = Quiz
        fields = [
            "id",
            "title",
            "description",
            "duration_minutes",
            "passing_score",
            "questions_count",
            "questions",
        ]


class LessonSerializer(serializers.ModelSerializer):
    module_title = serializers.CharField(source="module.title", read_only=True)
    module_order = serializers.IntegerField(source="module.order", read_only=True)
    exercises = LessonExerciseSerializer(many=True, read_only=True)
    quizzes = LessonQuizSerializer(many=True, read_only=True)

    class Meta:
        model = Lesson
        fields = [
            "id",
            "module",
            "module_title",
            "module_order",
            "title",
            "slug",
            "summary",
            "objectives",
            "prerequisites",
            "content",
            "order",
            "estimated_duration_minutes",
            "difficulty",
            "is_published",
            "requires_validation",
            "exercises",
            "quizzes",
            "created_at",
            "updated_at",
        ]
