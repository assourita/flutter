from django.urls import path

from .views import (
    CodeRunView,
    CodeSnippetDetailView,
    CodeSnippetListCreateView,
    CodeTemplatesView,
    RecentCodeRunsView,
)

urlpatterns = [
    path("snippets/", CodeSnippetListCreateView.as_view(), name="code-snippets"),
    path("snippets/<int:pk>/", CodeSnippetDetailView.as_view(), name="code-snippet-detail"),
    path("run/", CodeRunView.as_view(), name="code-run"),
    path("templates/", CodeTemplatesView.as_view(), name="code-templates"),
    path("runs/", RecentCodeRunsView.as_view(), name="code-runs"),
]
