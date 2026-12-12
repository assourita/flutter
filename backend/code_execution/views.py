from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import CodeRun, CodeSnippet
from .serializers import CodeRunSerializer, CodeSnippetSerializer
from .services import get_template, list_templates, run_dart_code


class CodeSnippetListCreateView(generics.ListCreateAPIView):
    serializer_class = CodeSnippetSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return CodeSnippet.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class CodeSnippetDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = CodeSnippetSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return CodeSnippet.objects.filter(user=self.request.user)


class CodeRunView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        source = request.data.get("source") or request.data.get("code") or ""
        if not str(source).strip():
            return Response({"detail": "Code requis."}, status=status.HTTP_400_BAD_REQUEST)

        snippet_id = request.data.get("snippet_id")
        snippet = None
        if snippet_id:
            snippet = CodeSnippet.objects.filter(pk=snippet_id, user=request.user).first()

        result = run_dart_code(str(source))
        run = CodeRun.objects.create(
            user=request.user,
            snippet=snippet,
            source=str(source),
            stdout=result.get("stdout", ""),
            stderr=result.get("stderr", ""),
            status=result.get("status", CodeRun.Status.ERROR),
            duration_ms=result.get("duration_ms", 0),
        )
        payload = CodeRunSerializer(run).data
        payload["warnings"] = result.get("warnings") or []
        payload["hint"] = result.get("hint") or ""
        return Response(payload, status=status.HTTP_201_CREATED)


class CodeTemplatesView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        template_id = request.query_params.get("id")
        if template_id:
            template = get_template(template_id)
            if not template:
                return Response({"detail": "Modèle introuvable."}, status=status.HTTP_404_NOT_FOUND)
            return Response(template)
        return Response({"results": list_templates()})


class RecentCodeRunsView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        runs = CodeRun.objects.filter(user=request.user).order_by("-created_at")[:10]
        return Response({"results": CodeRunSerializer(runs, many=True).data})
