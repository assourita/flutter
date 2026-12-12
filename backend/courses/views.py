from rest_framework import generics, permissions

from .models import Course, Module
from .serializers import CourseSerializer, ModuleSerializer


class CourseListView(generics.ListAPIView):
    queryset = Course.objects.filter(status=Course.Status.PUBLISHED).prefetch_related(
        "modules__lessons"
    )
    serializer_class = CourseSerializer
    permission_classes = [permissions.IsAuthenticated]


class ModuleListView(generics.ListAPIView):
    queryset = Module.objects.select_related("course").prefetch_related("lessons")
    serializer_class = ModuleSerializer
    permission_classes = [permissions.IsAuthenticated]


class ModuleDetailView(generics.RetrieveAPIView):
    queryset = Module.objects.select_related("course").prefetch_related("lessons")
    serializer_class = ModuleSerializer
    permission_classes = [permissions.IsAuthenticated]
