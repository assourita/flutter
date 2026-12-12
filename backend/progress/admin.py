from django.contrib import admin

from .models import LessonProgress, StudySession


@admin.register(LessonProgress)
class LessonProgressAdmin(admin.ModelAdmin):
    list_display = ("user", "lesson", "status", "updated_at")
    list_filter = ("status",)


@admin.register(StudySession)
class StudySessionAdmin(admin.ModelAdmin):
    list_display = ("user", "lesson", "started_at", "duration_seconds")
