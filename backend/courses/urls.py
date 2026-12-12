from django.urls import path

from .views import CourseListView, ModuleDetailView, ModuleListView

urlpatterns = [
    path("courses/", CourseListView.as_view(), name="course-list"),
    path("modules/", ModuleListView.as_view(), name="module-list"),
    path("modules/<int:pk>/", ModuleDetailView.as_view(), name="module-detail"),
]
