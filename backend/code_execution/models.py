from django.conf import settings
from django.db import models


class CodeSnippet(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="code_snippets",
    )
    title = models.CharField(max_length=200, default="Sans titre")
    language = models.CharField(max_length=20, default="dart")
    source = models.TextField()
    lesson_id = models.PositiveIntegerField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-updated_at"]

    def __str__(self) -> str:
        return self.title


class CodeRun(models.Model):
    class Status(models.TextChoices):
        PENDING = "pending", "En attente"
        SUCCESS = "success", "Succès"
        ERROR = "error", "Erreur"
        TIMEOUT = "timeout", "Timeout"

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="code_runs",
    )
    snippet = models.ForeignKey(
        CodeSnippet,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="runs",
    )
    source = models.TextField()
    stdout = models.TextField(blank=True)
    stderr = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDING)
    duration_ms = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
