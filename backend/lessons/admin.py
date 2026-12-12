from django.contrib import admin

from .models import Lesson


@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    list_display = ("title", "module", "order", "difficulty", "is_published")
    list_filter = ("difficulty", "is_published", "module")
    search_fields = ("title",)
    ordering = ("module__order", "order")
