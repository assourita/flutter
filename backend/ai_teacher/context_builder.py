"""
Construit le contexte pédagogique transmis au professeur IA.
"""

from __future__ import annotations

from lessons.models import Lesson
from progress.models import LessonProgress
from progress.services import resume_lesson_for_user


def build_learner_context(user, raw_context: dict | None = None) -> dict:
    context = dict(raw_context or {})

    lesson = None
    lesson_id = context.get("lesson_id")
    if lesson_id:
        lesson = (
            Lesson.objects.filter(pk=lesson_id, is_published=True)
            .select_related("module")
            .first()
        )

    if lesson is None:
        resume = resume_lesson_for_user(user)
        if resume is not None:
            lesson = resume
            context.setdefault("lesson_id", resume.id)

    if lesson is not None:
        content = lesson.content or {}
        context.update(
            {
                "lesson_id": lesson.id,
                "lesson_title": lesson.title,
                "lesson_summary": lesson.summary,
                "module_id": lesson.module_id,
                "module_title": lesson.module.title,
                "module_order": lesson.module.order,
                "objectives": lesson.objectives or [],
                "prerequisites": lesson.prerequisites or [],
                "definitions": content.get("definitions") or [],
                "summary_points": content.get("summary") or [],
                "checkpoint_question": content.get("checkpoint_question") or "",
                "exam_tips": content.get("exam_tips") or [],
                "guided_exercise": content.get("guided_exercise") or {},
                "common_errors": content.get("common_errors") or [],
            }
        )

    progress_entries = LessonProgress.objects.filter(user=user)
    context["progress"] = {
        "completed": progress_entries.filter(status=LessonProgress.Status.COMPLETED).count(),
        "in_progress": progress_entries.filter(status=LessonProgress.Status.IN_PROGRESS).count(),
        "to_review": progress_entries.filter(status=LessonProgress.Status.TO_REVIEW).count(),
    }
    context.setdefault("exam_date", "2026-12-14")
    context.setdefault("exam_goal", "Réussir l'examen Flutter")
    return context


def format_context_for_prompt(context: dict) -> str:
    definitions = context.get("definitions") or []
    definition_lines = [
        f"- {item.get('term')}: {item.get('definition')}"
        for item in definitions[:4]
        if isinstance(item, dict)
    ]
    objectives = context.get("objectives") or []
    summary_points = context.get("summary_points") or []
    progress = context.get("progress") or {}

    parts = [
        f"Leçon: {context.get('lesson_title') or 'non précisée'}",
        f"Module: {context.get('module_title') or 'non précisé'} (ordre {context.get('module_order') or '?'})",
        f"Objectif examen: {context.get('exam_goal')} — {context.get('exam_date')}",
        (
            "Progression apprenant: "
            f"{progress.get('completed', 0)} terminées, "
            f"{progress.get('in_progress', 0)} en cours, "
            f"{progress.get('to_review', 0)} à revoir"
        ),
    ]
    if objectives:
        parts.append("Objectifs: " + " | ".join(objectives[:3]))
    if definition_lines:
        parts.append("Définitions clés:\n" + "\n".join(definition_lines))
    if summary_points:
        parts.append("À retenir: " + " | ".join(summary_points[:3]))
    if context.get("checkpoint_question"):
        parts.append(f"Question de validation: {context['checkpoint_question']}")
    if context.get("common_errors"):
        parts.append("Erreurs fréquentes: " + " | ".join(context["common_errors"][:3]))
    return "\n".join(parts)
