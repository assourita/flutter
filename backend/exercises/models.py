from django.conf import settings
from django.db import models

from lessons.models import Lesson


class Exercise(models.Model):
    class Difficulty(models.TextChoices):
        BEGINNER = "beginner", "Débutant"
        INTERMEDIATE = "intermediate", "Intermédiaire"
        ADVANCED = "advanced", "Avancé"
        EXAM = "exam", "Niveau examen"

    class ExerciseType(models.TextChoices):
        COMPLETE = "complete", "Compléter un programme"
        FIX = "fix", "Corriger un programme"
        FIND_BUG = "find_bug", "Trouver une erreur"
        PREDICT = "predict", "Prédire le résultat"
        WRITE_FUNCTION = "write_function", "Écrire une fonction"
        WRITE_CLASS = "write_class", "Créer une classe"
        COLLECTION = "collection", "Manipuler une collection"
        BUILD = "build", "Construire un programme"
        ANALYZE = "analyze", "Analyser un code"

    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE, related_name="exercises")
    title = models.CharField(max_length=200)
    statement = models.TextField()
    objective = models.TextField(blank=True)
    instructions = models.TextField(blank=True)
    example = models.TextField(blank=True)
    constraints = models.TextField(blank=True)
    starter_code = models.TextField(blank=True)
    difficulty = models.CharField(
        max_length=20,
        choices=Difficulty.choices,
        default=Difficulty.BEGINNER,
    )
    exercise_type = models.CharField(
        max_length=30,
        choices=ExerciseType.choices,
        default=ExerciseType.WRITE_FUNCTION,
    )
    expected_behavior = models.TextField(blank=True)
    correction = models.TextField(blank=True)
    test_cases = models.JSONField(default=list, blank=True)
    hints = models.JSONField(default=list, blank=True)
    order = models.PositiveIntegerField(default=1)
    is_guided = models.BooleanField(default=False)

    class Meta:
        ordering = ["lesson", "order"]

    def __str__(self) -> str:
        return self.title


class ExerciseAttempt(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="exercise_attempts",
    )
    exercise = models.ForeignKey(Exercise, on_delete=models.CASCADE, related_name="attempts")
    submitted_code = models.TextField()
    result = models.JSONField(default=dict, blank=True)
    score = models.FloatField(default=0)
    passed = models.BooleanField(default=False)
    feedback = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
