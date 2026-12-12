"""
Professeur IA pédagogique avec modes, contexte de leçon et mémoire de conversation.
"""

from __future__ import annotations

from django.conf import settings

from .context_builder import build_learner_context, format_context_for_prompt
from .models import AIConversation, AIMessage
from .prompts import build_system_prompt


class AITeacherService:
    def chat(self, *, user, message: str, mode: str = "question", context: dict | None = None, conversation_id=None):
        enriched = build_learner_context(user, context)
        conversation = self._get_or_create_conversation(user, mode, enriched, conversation_id)

        # Keep latest pedagogical context on the conversation.
        merged_context = {**(conversation.context or {}), **enriched, "mode": conversation.mode}
        conversation.context = merged_context
        if enriched.get("lesson_title"):
            conversation.title = f"{conversation.get_mode_display()} · {enriched['lesson_title']}"
        conversation.save(update_fields=["context", "title", "updated_at", "mode"])

        AIMessage.objects.create(
            conversation=conversation,
            role=AIMessage.Role.USER,
            content=message,
            metadata={"mode": conversation.mode},
        )

        history = list(
            conversation.messages.order_by("-created_at")[:8].values("role", "content")
        )
        history.reverse()

        reply = self._generate(
            message=message,
            mode=conversation.mode,
            context=merged_context,
            history=history,
        )
        AIMessage.objects.create(
            conversation=conversation,
            role=AIMessage.Role.ASSISTANT,
            content=reply,
            metadata={"mode": conversation.mode},
        )
        conversation.save(update_fields=["updated_at"])

        return {
            "conversation_id": conversation.id,
            "mode": conversation.mode,
            "reply": reply,
            "context": {
                "lesson_id": merged_context.get("lesson_id"),
                "lesson_title": merged_context.get("lesson_title"),
                "module_title": merged_context.get("module_title"),
            },
            "suggestions": self._suggestions(conversation.mode, merged_context),
        }

    def explain_code(self, *, user, code: str, context: dict | None = None):
        prompt = (
            "Explique ce code Dart/Flutter ligne par ligne, simplement, "
            f"pour un débutant.\n\n```dart\n{code}\n```"
        )
        return self.chat(user=user, message=prompt, mode="explain_code", context=context)

    def correct_code(self, *, user, code: str, statement: str = "", context: dict | None = None):
        prompt = (
            "Analyse ce code sans donner immédiatement la solution complète. "
            "Identifie ce qui est compris, l'erreur probable, donne un indice, "
            "puis propose une piste de correction.\n\n"
            f"Énoncé: {statement or 'non fourni'}\n\n```dart\n{code}\n```"
        )
        return self.chat(user=user, message=prompt, mode="correct", context=context)

    def generate_exercise(self, *, user, topic: str, level: str = "beginner"):
        prompt = (
            f"Crée un exercice Dart/Flutter sur « {topic} » (niveau {level}). "
            "Fournis l'énoncé, un exemple attendu, des contraintes et un indice — "
            "sans solution complète."
        )
        return self.chat(
            user=user,
            message=prompt,
            mode="teach",
            context={"topic": topic, "level": level, "title": f"Exercice · {topic}"},
        )

    def recommend_revision(self, *, user):
        prompt = (
            "Recommande la prochaine action de révision pour l'examen Flutter "
            "du 14 décembre 2026, en te basant sur ma progression réelle."
        )
        return self.chat(user=user, message=prompt, mode="review", context={"goal": "exam"})

    def list_conversations(self, *, user, limit: int = 20):
        qs = AIConversation.objects.filter(user=user).order_by("-updated_at")[:limit]
        return [
            {
                "id": item.id,
                "title": item.title or f"Conversation {item.id}",
                "mode": item.mode,
                "lesson_title": (item.context or {}).get("lesson_title"),
                "updated_at": item.updated_at,
            }
            for item in qs
        ]

    def get_conversation(self, *, user, conversation_id: int):
        conversation = AIConversation.objects.get(pk=conversation_id, user=user)
        messages = [
            {
                "id": message.id,
                "role": message.role,
                "content": message.content,
                "created_at": message.created_at,
            }
            for message in conversation.messages.all()
        ]
        return {
            "id": conversation.id,
            "title": conversation.title,
            "mode": conversation.mode,
            "context": {
                "lesson_id": (conversation.context or {}).get("lesson_id"),
                "lesson_title": (conversation.context or {}).get("lesson_title"),
                "module_title": (conversation.context or {}).get("module_title"),
            },
            "messages": messages,
            "suggestions": self._suggestions(conversation.mode, conversation.context or {}),
        }

    def _get_or_create_conversation(self, user, mode, context, conversation_id):
        valid_mode = mode if mode in AIConversation.Mode.values else AIConversation.Mode.QUESTION
        if conversation_id:
            try:
                conversation = AIConversation.objects.get(pk=conversation_id, user=user)
                if mode and mode in AIConversation.Mode.values:
                    conversation.mode = mode
                return conversation
            except AIConversation.DoesNotExist:
                pass
        return AIConversation.objects.create(
            user=user,
            mode=valid_mode,
            title=(context or {}).get("title")
            or (
                f"{dict(AIConversation.Mode.choices).get(valid_mode, 'Session')} · "
                f"{(context or {}).get('lesson_title') or 'Flutter'}"
            ),
            context=context or {},
        )

    def _generate(self, *, message: str, mode: str, context: dict, history: list[dict]) -> str:
        if settings.AI_API_KEY:
            try:
                return self._call_llm(message=message, mode=mode, context=context, history=history)
            except Exception as exc:  # noqa: BLE001
                local = self._local_reply(message=message, mode=mode, context=context, history=history)
                return (
                    f"{local}\n\n"
                    f"(Note: service IA distant indisponible — {exc.__class__.__name__}. "
                    "Réponse locale utilisée.)"
                )
        return self._local_reply(message=message, mode=mode, context=context, history=history)

    def _call_llm(self, *, message: str, mode: str, context: dict, history: list[dict]) -> str:
        import httpx

        system_prompt = build_system_prompt(mode)
        context_block = format_context_for_prompt(context)
        messages = [{"role": "system", "content": f"{system_prompt}\n\nContexte pédagogique:\n{context_block}"}]

        for item in history[:-1]:
            role = "assistant" if item["role"] == "assistant" else "user"
            messages.append({"role": role, "content": item["content"]})

        messages.append(
            {
                "role": "user",
                "content": f"Mode demandé: {mode}\n\nMessage de l'apprenant:\n{message}",
            }
        )

        payload = {
            "model": settings.AI_MODEL,
            "messages": messages,
            "max_tokens": settings.AI_MAX_TOKENS,
            "temperature": 0.35,
        }
        headers = {
            "Authorization": f"Bearer {settings.AI_API_KEY}",
            "Content-Type": "application/json",
        }
        url = f"{settings.AI_BASE_URL.rstrip('/')}/chat/completions"
        with httpx.Client(timeout=60.0) as client:
            response = client.post(url, json=payload, headers=headers)
            response.raise_for_status()
            data = response.json()
        return data["choices"][0]["message"]["content"]

    def _local_reply(self, *, message: str, mode: str, context: dict, history: list[dict]) -> str:
        topic = context.get("lesson_title") or context.get("topic") or "cette notion"
        module = context.get("module_title") or "ton parcours"
        definitions = context.get("definitions") or []
        summary = context.get("summary_points") or []
        checkpoint = context.get("checkpoint_question") or f"Peux-tu m'expliquer {topic} avec un exemple ?"
        errors = context.get("common_errors") or []
        lower = message.lower()
        previous_user = [item["content"] for item in history if item["role"] == "user"]

        definition_text = ""
        if definitions:
            first = definitions[0]
            if isinstance(first, dict):
                definition_text = f"**Définition** — {first.get('term')}: {first.get('definition')}"

        if mode == "teach":
            return (
                f"Cours guidé — {topic} ({module})\n\n"
                f"1) Analogie\n"
                f"Imagine {topic} comme une brique claire de ton application Flutter : "
                f"si tu la comprends, tu construis plus vite et avec moins d'erreurs.\n\n"
                f"2) {definition_text or f'Definition — {topic} est une notion essentielle a maitriser pour l examen.'}\n\n"
                f"3) Mini-exemple Dart\n"
                f"```dart\n"
                f"void main() {{\n"
                f"  // Exemple lié à: {topic}\n"
                f"  print('Je travaille {topic}');\n"
                f"}}\n"
                f"```\n\n"
                f"4) Vérification\n"
                f"{checkpoint}\n\n"
                f"Réponds avec tes mots. Ensuite je corrige et j'avance à l'étape suivante."
            )

        if mode == "explain_code" or ("explique" in lower and "ligne" in lower):
            return (
                f"Explication de code — focus {topic}\n\n"
                "Méthode :\n"
                "1. Quel est l'objectif du programme ?\n"
                "2. Quelles sont les déclarations (variables, fonctions, widgets) ?\n"
                "3. Quel est le flux d'exécution de haut en bas ?\n\n"
                "Colle un extrait précis si tu veux une lecture ligne par ligne complète.\n"
                + (f"\nPièges fréquents sur cette leçon :\n- " + "\n- ".join(errors[:3]) if errors else "")
            )

        if mode == "correct" or "corrige" in lower:
            return (
                f"Correction pédagogique — {topic}\n\n"
                "Je ne donne pas la solution complète tout de suite.\n\n"
                "1. Ce que tu vises : quel résultat attendu ?\n"
                "2. Erreur probable : type, null safety, accolades, mauvaise signature, ou setState oublié.\n"
                "3. Indice : relis la déclaration et le flux avant le point d'échec.\n\n"
                "Réessaie, puis envoie ton nouveau code. Si tu bloques encore, je détaillerai la correction."
            )

        if mode == "quiz" or "interroge" in lower:
            start_words = ("interroge", "question", "quiz", "oral", "examen")
            is_start_request = any(word in lower for word in start_words) and len(message.split()) <= 8
            last_assistant = next(
                (item["content"] for item in reversed(history) if item["role"] == "assistant"),
                "",
            )
            asked_already = "Question" in last_assistant or "Interrogation" in last_assistant

            if is_start_request or not asked_already:
                return (
                    f"Interrogation — {topic}\n\n"
                    f"Question 1 :\n{checkpoint}\n\n"
                    "Réponds avec tes mots. Je corrigerai, puis j'enchaînerai."
                )
            return (
                f"Correction rapide\n\n"
                f"Ta réponse est reçue. Sur {topic}, retiens :\n"
                + (
                    "\n".join(f"- {point}" for point in summary[:3])
                    if summary
                    else f"- Maitrise la definition et un exemple de {topic}."
                )
                + "\n\nQuestion suivante :\n"
                + "Donne un mini-exemple de code qui utilise cette notion.\n\n"
                + "Reponds brievement."
            )

        if mode == "review":
            progress = context.get("progress") or {}
            return (
                "Plan de révision examen (14 décembre 2026)\n\n"
                f"État actuel : {progress.get('completed', 0)} leçons terminées, "
                f"{progress.get('to_review', 0)} à revoir.\n\n"
                f"Priorité immédiate : {topic} ({module}).\n\n"
                "Aujourd'hui :\n"
                f"1. Revoir {topic} + faire l'exercice guidé\n"
                "2. Répondre à une mini-interrogation\n"
                "3. Écrire un exemple de mémoire dans le Code Lab\n\n"
                "Demain :\n"
                "1. POO (classes/constructeurs)\n"
                "2. Widgets (Row/Column/Scaffold)\n"
                "3. StatefulWidget + setState\n\n"
                "Dis-moi la notion qui te bloque le plus et on commence maintenant."
            )

        if mode == "exam":
            return (
                "Simulation d'examen (sans barème ouvert)\n\n"
                f"Sujet lié à {topic} :\n"
                f"{checkpoint}\n\n"
                "Consignes :\n"
                "- Réponds comme en examen\n"
                "- Donne un exemple de code si pertinent\n"
                "- N'ouvre pas tes notes\n\n"
                "Quand tu as fini, envoie ta réponse. Je corrigerai ensuite."
            )

        # Free question mode with lesson-aware answer.
        if any(word in lower for word in ["différence", "difference", "versus", "vs"]):
            return (
                f"Bonne question de comparaison sur {topic}.\n\n"
                f"{definition_text or f'D’abord, clarifissons {topic}.'}\n\n"
                "Méthode de réponse examen :\n"
                "1. Définis chaque notion\n"
                "2. Donne 1 point commun\n"
                "3. Donne 2 différences\n"
                "4. Illustre avec un mini-exemple\n\n"
                f"À toi : applique cette méthode à ta question « {message} ».\n"
                "Écris ta réponse, je la corrige ensuite."
            )

        return (
            f"Je suis ton professeur pour {topic} ({module}).\n\n"
            f"{definition_text}\n\n".strip()
            + "\n\n"
            f"Tu as demandé : « {message} ».\n\n"
            "Réponse structurée :\n"
            f"1. Idée clé : concentre-toi sur le rôle de {topic} dans un programme réel.\n"
            "2. Exemple minimal : ouvre le Code Lab et reproduis l'exemple de la leçon.\n"
            f"3. Vérification : {checkpoint}\n\n"
            "Choisis maintenant :\n"
            "- une explication plus simple\n"
            "- un autre exemple\n"
            "- une interrogation\n"
            "- une correction de ton code"
        )

    def _suggestions(self, mode: str, context: dict) -> list[str]:
        topic = context.get("lesson_title") or "cette notion"
        mapping = {
            "teach": [
                f"Enseigne-moi {topic} étape par étape",
                "Donne-moi une analogie plus simple",
                "Montre un autre exemple",
            ],
            "question": [
                f"Quelle est l'idée essentielle de {topic} ?",
                "Pourquoi cette notion est importante à l'examen ?",
                "Donne un piège fréquent",
            ],
            "explain_code": [
                "Explique ce code ligne par ligne",
                "Quel est le rôle de chaque instruction ?",
                "Quels bugs possibles vois-tu ?",
            ],
            "correct": [
                "Voici mon code, donne-moi un indice",
                "Où est l'erreur probable ?",
                "Propose une piste sans solution complète",
            ],
            "quiz": [
                "Interroge-moi",
                "Pose une question niveau examen",
                "Corrige ma réponse précédente",
            ],
            "review": [
                "Que dois-je réviser aujourd'hui ?",
                "Fais-moi un plan jusqu'au 14 décembre",
                "Quelles sont mes priorités ?",
            ],
            "exam": [
                "Lance une question d'examen",
                "Simule une analyse de code",
                "Corrige ma copie",
            ],
        }
        return mapping.get(mode, mapping["question"])
