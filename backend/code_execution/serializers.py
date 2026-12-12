from rest_framework import serializers

from .models import CodeRun, CodeSnippet


class CodeSnippetSerializer(serializers.ModelSerializer):
    class Meta:
        model = CodeSnippet
        fields = ["id", "title", "language", "source", "lesson_id", "created_at", "updated_at"]
        read_only_fields = ["created_at", "updated_at"]


class CodeRunSerializer(serializers.ModelSerializer):
    class Meta:
        model = CodeRun
        fields = [
            "id",
            "snippet",
            "source",
            "stdout",
            "stderr",
            "status",
            "duration_ms",
            "created_at",
        ]
        read_only_fields = ["stdout", "stderr", "status", "duration_ms", "created_at"]
