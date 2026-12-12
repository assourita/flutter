from rest_framework import serializers

from .models import LessonProgress


class LessonProgressSerializer(serializers.ModelSerializer):
    lesson_title = serializers.CharField(source="lesson.title", read_only=True)
    module_id = serializers.IntegerField(source="lesson.module_id", read_only=True)

    class Meta:
        model = LessonProgress
        fields = [
            "id",
            "lesson",
            "lesson_title",
            "module_id",
            "status",
            "last_position",
            "completion_date",
            "study_seconds",
            "updated_at",
        ]
