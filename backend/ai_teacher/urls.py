from django.urls import path

from .views import (
    ChatView,
    ConversationDetailView,
    ConversationListView,
    CorrectCodeView,
    ExplainCodeView,
    GenerateExerciseView,
    RecommendRevisionView,
)

urlpatterns = [
    path("chat/", ChatView.as_view(), name="ai-chat"),
    path("conversations/", ConversationListView.as_view(), name="ai-conversations"),
    path("conversations/<int:pk>/", ConversationDetailView.as_view(), name="ai-conversation-detail"),
    path("explain-code/", ExplainCodeView.as_view(), name="ai-explain-code"),
    path("correct-code/", CorrectCodeView.as_view(), name="ai-correct-code"),
    path("generate-exercise/", GenerateExerciseView.as_view(), name="ai-generate-exercise"),
    path("recommend-revision/", RecommendRevisionView.as_view(), name="ai-recommend-revision"),
]
