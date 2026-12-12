from rest_framework import serializers

from lessons.models import Lesson
from .models import Course, Module


class LessonSummarySerializer(serializers.ModelSerializer):
    class Meta:
        model = Lesson
        fields = [
            "id",
            "title",
            "summary",
            "order",
            "estimated_duration_minutes",
            "difficulty",
            "requires_validation",
        ]


class ModuleSerializer(serializers.ModelSerializer):
    lessons = LessonSummarySerializer(many=True, read_only=True)
    lessons_count = serializers.IntegerField(source="lessons.count", read_only=True)

    class Meta:
        model = Module
        fields = [
            "id",
            "course",
            "title",
            "description",
            "order",
            "estimated_duration_minutes",
            "level",
            "lessons_count",
            "lessons",
        ]


class CourseSerializer(serializers.ModelSerializer):
    modules = ModuleSerializer(many=True, read_only=True)
    modules_count = serializers.IntegerField(source="modules.count", read_only=True)

    class Meta:
        model = Course
        fields = [
            "id",
            "title",
            "description",
            "level",
            "status",
            "modules_count",
            "modules",
            "created_at",
            "updated_at",
        ]
