from django.db import models

from courses.models import Module


class Lesson(models.Model):
    class Difficulty(models.TextChoices):
        BEGINNER = "beginner", "Débutant"
        INTERMEDIATE = "intermediate", "Intermédiaire"
        ADVANCED = "advanced", "Avancé"
        EXAM = "exam", "Niveau examen"

    module = models.ForeignKey(Module, on_delete=models.CASCADE, related_name="lessons")
    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=220, blank=True)
    summary = models.TextField(blank=True)
    objectives = models.JSONField(default=list, blank=True)
    prerequisites = models.JSONField(default=list, blank=True)
    content = models.JSONField(default=dict, blank=True)
    order = models.PositiveIntegerField(default=1)
    estimated_duration_minutes = models.PositiveIntegerField(default=20)
    difficulty = models.CharField(
        max_length=20,
        choices=Difficulty.choices,
        default=Difficulty.BEGINNER,
    )
    is_published = models.BooleanField(default=True)
    requires_validation = models.BooleanField(
        default=False,
        help_text="Si vrai, un quiz/exercice peut être requis avant la leçon suivante.",
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["module__order", "order"]
        unique_together = ("module", "order")

    def __str__(self) -> str:
        return self.title
