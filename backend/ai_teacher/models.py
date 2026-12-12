from django.conf import settings
from django.db import models


class AIConversation(models.Model):
    class Mode(models.TextChoices):
        TEACH = "teach", "Cours"
        QUESTION = "question", "Questions libres"
        EXPLAIN_CODE = "explain_code", "Explication de code"
        CORRECT = "correct", "Correction"
        QUIZ = "quiz", "Interrogation"
        REVIEW = "review", "Révision"
        EXAM = "exam", "Simulation d'examen"

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="ai_conversations",
    )
    mode = models.CharField(max_length=20, choices=Mode.choices, default=Mode.QUESTION)
    title = models.CharField(max_length=200, blank=True)
    context = models.JSONField(default=dict, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-updated_at"]

    def __str__(self) -> str:
        return self.title or f"Conversation {self.pk}"


class AIMessage(models.Model):
    class Role(models.TextChoices):
        USER = "user", "Apprenant"
        ASSISTANT = "assistant", "Professeur"
        SYSTEM = "system", "Système"

    conversation = models.ForeignKey(
        AIConversation,
        on_delete=models.CASCADE,
        related_name="messages",
    )
    role = models.CharField(max_length=20, choices=Role.choices)
    content = models.TextField()
    metadata = models.JSONField(default=dict, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["created_at"]
