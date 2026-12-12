from rest_framework import permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import AIConversation
from .services import AITeacherService


class ChatView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        message = (request.data.get("message") or "").strip()
        if not message:
            return Response({"detail": "Message requis."}, status=status.HTTP_400_BAD_REQUEST)

        service = AITeacherService()
        result = service.chat(
            user=request.user,
            message=message,
            mode=request.data.get("mode", "question"),
            context=request.data.get("context") or {},
            conversation_id=request.data.get("conversation_id"),
        )
        return Response(result)


class ConversationListView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        service = AITeacherService()
        return Response({"results": service.list_conversations(user=request.user)})


class ConversationDetailView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request, pk: int):
        service = AITeacherService()
        try:
            return Response(service.get_conversation(user=request.user, conversation_id=pk))
        except AIConversation.DoesNotExist:
            return Response({"detail": "Conversation introuvable."}, status=status.HTTP_404_NOT_FOUND)


class ExplainCodeView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        code = (request.data.get("code") or "").strip()
        if not code:
            return Response({"detail": "Code requis."}, status=status.HTTP_400_BAD_REQUEST)
        service = AITeacherService()
        return Response(
            service.explain_code(user=request.user, code=code, context=request.data.get("context") or {})
        )


class CorrectCodeView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        code = (request.data.get("code") or "").strip()
        if not code:
            return Response({"detail": "Code requis."}, status=status.HTTP_400_BAD_REQUEST)
        service = AITeacherService()
        return Response(
            service.correct_code(
                user=request.user,
                code=code,
                statement=request.data.get("statement", ""),
                context=request.data.get("context") or {},
            )
        )


class GenerateExerciseView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        topic = (request.data.get("topic") or "").strip()
        if not topic:
            return Response({"detail": "Sujet requis."}, status=status.HTTP_400_BAD_REQUEST)
        service = AITeacherService()
        return Response(
            service.generate_exercise(
                user=request.user,
                topic=topic,
                level=request.data.get("level", "beginner"),
            )
        )


class RecommendRevisionView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        service = AITeacherService()
        return Response(service.recommend_revision(user=request.user))
