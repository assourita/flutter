"""
Root URL configuration for Flutter Learning Studio.
"""

from django.contrib import admin
from django.http import JsonResponse
from django.urls import include, path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView


def health(_request):
    return JsonResponse({"status": "ok", "service": "flutter-learning-studio"})


urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/health/", health, name="health"),
    path("api/auth/login/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("api/auth/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
    path("api/auth/", include("accounts.urls")),
    path("api/", include("courses.urls")),
    path("api/", include("lessons.urls")),
    path("api/progress/", include("progress.urls")),
    path("api/ai/", include("ai_teacher.urls")),
    path("api/exercises/", include("exercises.urls")),
    path("api/quizzes/", include("quizzes.urls")),
    path("api/exams/", include("exams.urls")),
    path("api/code/", include("code_execution.urls")),
    path("api/analytics/", include("analytics.urls")),
]
