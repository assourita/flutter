"""
Transforme une leçon (pack / knowledge_base) en cours narratif
style « Jour 2 — fonctions, collections, POO ».
"""

from __future__ import annotations

import re
from typing import Any


def _paras(text: str) -> list[str]:
    chunks = [p.strip() for p in re.split(r"\n\s*\n|(?<=\.)\s+(?=[A-ZÀÂÄÉÈÊËÎÏÔÙÛÜÇ«])", text or "") if p.strip()]
    if len(chunks) <= 1 and text:
        # Découpe douce sur phrases si un seul bloc long
        parts = re.split(r"(?<=[.!?])\s+", text.strip())
        buf, out = [], []
        for part in parts:
            buf.append(part)
            if len(" ".join(buf)) > 180:
                out.append(" ".join(buf))
                buf = []
        if buf:
            out.append(" ".join(buf))
        return out or [text.strip()]
    return chunks


def _guess_result(code: str) -> str | None:
    prints = re.findall(r"print\((.+?)\);", code or "", flags=re.DOTALL)
    if not prints:
        return None
    lines = []
    for expr in prints[:5]:
        expr = " ".join(expr.split())
        if (expr.startswith("'") and expr.endswith("'")) or (expr.startswith('"') and expr.endswith('"')):
            lines.append(expr[1:-1])
        elif "$" in expr:
            lines.append(f"(sortie interpolée) {expr}")
        else:
            lines.append(expr)
    return "\n".join(lines) if lines else None


def _level_label(module_order: int) -> str:
    if module_order <= 4:
        return "Débutant"
    if module_order <= 8:
        return "Débutant → intermédiaire"
    if module_order <= 12:
        return "Intermédiaire"
    return "Intermédiaire → examen"


def build_narrative(
    *,
    title: str,
    module_title: str,
    module_order: int,
    entry: dict[str, Any] | None = None,
    legacy: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Construit un cours narratif complet à partir d'une entrée pack ou d'un contenu legacy."""
    entry = entry or {}
    legacy = legacy or {}

    intro = entry.get("intro") or legacy.get("introduction") or ""
    analogy = entry.get("analogy") or legacy.get("analogy") or ""
    explanation = entry.get("explanation") or legacy.get("explanation") or ""
    definition = entry.get("definition") or ""
    definitions = entry.get("definitions") or legacy.get("definitions") or []
    errors = entry.get("errors") or legacy.get("common_errors") or []
    practices = entry.get("practices") or legacy.get("best_practices") or []
    source = entry.get("source") or ""
    question = entry.get("question") or legacy.get("checkpoint_question") or ""

    examples = legacy.get("examples") or []
    if not examples and entry.get("code"):
        examples = [
            {
                "title": f"Exemple de référence — {title}",
                "code": entry["code"],
                "commentary": "",
                "expected_output": entry.get("code_output") or _guess_result(entry["code"]),
                "walkthrough": [
                    {"line": a, "explanation": b} for a, b in (entry.get("lines") or [])
                ],
            }
        ]
        if entry.get("extra_code"):
            examples.append(
                {
                    "title": f"Variante d'entraînement — {title}",
                    "code": entry["extra_code"],
                    "commentary": "",
                    "expected_output": entry.get("extra_output") or _guess_result(entry["extra_code"]),
                    "walkthrough": [],
                }
            )

    objectives = legacy.get("objectives") or [
        f"Comprendre pourquoi « {title} » existe et quand l'utiliser.",
        f"Savoir lire et écrire un exemple minimal autour de « {title} ».",
        "Être capable d'expliquer le code à l'oral (examen).",
        "Éviter les erreurs fréquentes liées à cette notion.",
    ]

    prerequisites = legacy.get("prerequisites") or [
        f"Module précédent ou notions de base de « {module_title} »."
    ]

    duration = int(legacy.get("estimated_duration_minutes") or 25)

    hook_parts = []
    if intro:
        hook_parts.append(intro)
    if analogy:
        hook_parts.append(f"**Analogie :** {analogy}")
    if not hook_parts:
        hook_parts.append(
            f"Dans cette leçon du module « {module_title} », tu vas vraiment comprendre « {title} » : "
            "pas seulement la définition, mais le pourquoi, le code, le résultat, et ce qu'on te demandera à l'examen."
        )
    hook = "\n\n".join(hook_parts)

    chapters: list[dict[str, Any]] = []

    # Chapitre 1 — Motivation
    why_blocks: list[dict[str, Any]] = []
    for p in _paras(intro)[:3]:
        why_blocks.append({"type": "prose", "text": p})
    if analogy:
        why_blocks.append(
            {
                "type": "callout",
                "variant": "tip",
                "title": "Image mentale",
                "text": analogy,
            }
        )
    if definition:
        why_blocks.append(
            {
                "type": "callout",
                "variant": "remember",
                "title": "Définition à retenir",
                "text": definition,
            }
        )
    chapters.append(
        {
            "number": "1",
            "title": f"Pourquoi « {title} » existe-t-il ?",
            "sections": [
                {
                    "id": "1.1",
                    "title": "Le problème concret",
                    "blocks": why_blocks
                    or [
                        {
                            "type": "prose",
                            "text": f"Sans « {title} », ton code devient vite répétitif ou difficile à faire évoluer.",
                        }
                    ],
                }
            ],
        }
    )

    # Chapitre 2 — Explication progressive
    explain_paras = _paras(explanation)
    explain_sections = []
    if explain_paras:
        mid = max(1, len(explain_paras) // 2)
        explain_sections.append(
            {
                "id": "2.1",
                "title": "Comprendre l'idée",
                "blocks": [{"type": "prose", "text": p} for p in explain_paras[:mid]],
            }
        )
        if explain_paras[mid:]:
            explain_sections.append(
                {
                    "id": "2.2",
                    "title": "Aller plus loin",
                    "blocks": [{"type": "prose", "text": p} for p in explain_paras[mid:]],
                }
            )
    if definitions:
        explain_sections.append(
            {
                "id": f"2.{len(explain_sections) + 1}",
                "title": "Vocabulaire précis",
                "blocks": [
                    {
                        "type": "table",
                        "headers": ["Terme", "Signification"],
                        "rows": [
                            [d.get("term", ""), d.get("definition", "")]
                            for d in definitions
                            if isinstance(d, dict)
                        ],
                    },
                    {
                        "type": "callout",
                        "variant": "remember",
                        "title": "À l'oral d'examen",
                        "text": f"Cite 2 ou 3 termes du tableau et relie-les à un mini exemple de « {title} ».",
                    },
                ],
            }
        )
    if explain_sections:
        chapters.append(
            {
                "number": "2",
                "title": f"Comprendre « {title} » en profondeur",
                "sections": explain_sections,
            }
        )

    # Chapitre 3 — Exemples narrés (code + résultat + décomposition)
    example_sections = []
    for idx, ex in enumerate(examples[:3], start=1):
        if not isinstance(ex, dict) or not ex.get("code"):
            continue
        code = ex["code"]
        result = ex.get("expected_output") or _guess_result(code)
        blocks: list[dict[str, Any]] = []
        if ex.get("commentary"):
            blocks.append({"type": "prose", "text": ex["commentary"]})
        elif ex.get("why"):
            blocks.append({"type": "prose", "text": ex["why"]})
        else:
            blocks.append(
                {
                    "type": "prose",
                    "text": (
                        f"Regarde cet exemple. Lis-le une première fois sans t'arrêter aux détails, "
                        f"puis relis-le en te demandant : que ferait le programme ligne après ligne ?"
                    ),
                }
            )
        blocks.append(
            {
                "type": "code",
                "title": ex.get("title") or f"Exemple {idx}",
                "code": code,
                "result": result,
            }
        )
        walk = ex.get("walkthrough") or []
        if walk:
            blocks.append(
                {
                    "type": "table",
                    "headers": ["Ligne / fragment", "Ce que ça fait vraiment"],
                    "rows": [
                        [w.get("line", ""), w.get("explanation", "")]
                        for w in walk
                        if isinstance(w, dict)
                    ],
                }
            )
        blocks.append(
            {
                "type": "callout",
                "variant": "remember",
                "title": "À retenir",
                "text": (
                    f"Une fonction / notion comme « {title} » sert à organiser le code : "
                    "tu dois pouvoir expliquer le rôle de chaque ligne, pas seulement la recopier."
                    if idx == 1
                    else "Change une valeur, prédits le nouveau résultat, puis vérifie dans le Code Lab."
                ),
            }
        )
        example_sections.append(
            {
                "id": f"3.{idx}",
                "title": ex.get("title") or f"Exemple {idx}",
                "blocks": blocks,
            }
        )
    if example_sections:
        chapters.append(
            {
                "number": "3",
                "title": "Exemples guidés (code + résultat)",
                "sections": example_sections,
            }
        )

    # Chapitre 4 — Erreurs & bonnes pratiques
    habit_blocks: list[dict[str, Any]] = []
    if errors:
        habit_blocks.append(
            {
                "type": "prose",
                "text": "Avant l'examen, entraîne-toi à reconnaître ces pièges. Ce sont souvent ceux qui font perdre des points.",
            }
        )
        habit_blocks.append(
            {
                "type": "table",
                "headers": ["Erreur fréquente", "Comment l'éviter"],
                "rows": [
                    [
                        err,
                        practices[i]
                        if i < len(practices)
                        else "Relis l'exemple, prédits le résultat, puis corrige.",
                    ]
                    for i, err in enumerate(errors[:8])
                ],
            }
        )
    if practices:
        habit_blocks.append(
            {
                "type": "callout",
                "variant": "tip",
                "title": "Méthode d'entraînement",
                "text": " · ".join(practices[:4]),
            }
        )
    if habit_blocks:
        chapters.append(
            {
                "number": "4",
                "title": "Erreurs d'examen et bonnes habitudes",
                "sections": [
                    {
                        "id": "4.1",
                        "title": "Ce qui fait échouer… et ce qui fait réussir",
                        "blocks": habit_blocks,
                    }
                ],
            }
        )

    # Chapitre 5 — Mise en pratique
    guided = legacy.get("guided_exercise") or {
        "title": "Exercice guidé",
        "statement": f"Reproduis l'exemple de « {title} », change une valeur, exécute, explique l'effet.",
    }
    auto = legacy.get("autonomous_exercise") or {
        "title": "Exercice autonome",
        "statement": f"Inventes un mini exemple original qui utilise « {title} » sans recopier le cours.",
    }
    chapters.append(
        {
            "number": "5",
            "title": "Mise en pratique",
            "sections": [
                {
                    "id": "5.1",
                    "title": guided.get("title") or "Exercice guidé",
                    "blocks": [
                        {
                            "type": "prose",
                            "text": "Ne te contente pas de lire. Écris le code toi-même, même imparfaitement.",
                        },
                        {
                            "type": "exercise",
                            "title": guided.get("title") or "Exercice guidé",
                            "statement": guided.get("statement") or "",
                            "hint": "Commence par recopier l'exemple, puis modifie une seule valeur et prédits le résultat.",
                        },
                    ],
                },
                {
                    "id": "5.2",
                    "title": auto.get("title") or "Exercice autonome",
                    "blocks": [
                        {
                            "type": "exercise",
                            "title": auto.get("title") or "Défi personnel",
                            "statement": auto.get("statement") or "",
                            "hint": question
                            or "Explique ton programme à voix haute en 30 secondes.",
                        }
                    ],
                },
            ],
        }
    )

    exam_sheet = []
    if definition:
        exam_sheet.append(
            {
                "question": f"Qu'est-ce que « {title} » ?",
                "answer": definition,
            }
        )
    for d in definitions[:4]:
        if isinstance(d, dict) and d.get("term"):
            exam_sheet.append(
                {
                    "question": f"Qu'est-ce que {d['term']} ?",
                    "answer": d.get("definition") or "",
                }
            )
    for tip in (legacy.get("exam_tips") or [])[:4]:
        exam_sheet.append(
            {
                "question": "Point d'examen",
                "answer": tip,
            }
        )
    if not exam_sheet:
        exam_sheet = [
            {
                "question": f"Explique « {title} »",
                "answer": "Donne la définition, un mini exemple, et le résultat attendu.",
            }
        ]

    checklist = [
        f"Je sais expliquer pourquoi « {title} » est utile.",
        f"Je sais lire un exemple de « {title} » et prédire son résultat.",
        "Je sais décomposer le code ligne par ligne à l'oral.",
        "J'ai fait l'exercice guidé sans recopier bêtement.",
        "J'ai tenté l'exercice autonome.",
        "Je connais au moins 2 erreurs fréquentes à éviter.",
    ]

    program = [
        {"step": 1, "content": "Motivation & analogie", "minutes": 3},
        {"step": 2, "content": "Explication progressive", "minutes": 7},
        {"step": 3, "content": "Exemples code + résultat", "minutes": 8},
        {"step": 4, "content": "Erreurs d'examen", "minutes": 3},
        {"step": 5, "content": "Exercices pratiques", "minutes": 4},
    ]

    narrative = {
        "format": "narrative_v1",
        "course_label": f"Module {module_order} — {module_title}",
        "level": _level_label(module_order),
        "duration_minutes": duration,
        "hook": hook,
        "objectives": objectives,
        "prerequisites": prerequisites,
        "program": program,
        "chapters": chapters,
        "exam_sheet": exam_sheet,
        "checklist": checklist,
        "next_hint": (
            f"Ne passe pas à la leçon suivante sans avoir écrit au moins un mini exemple de « {title} ». "
            "C'est en codant que tu sauras si tu as vraiment compris."
        ),
        "source": source,
        # Compat : garde aussi les champs utiles au bas de page (quiz/exercices liés)
        "introduction": intro,
        "analogy": analogy,
        "definitions": definitions,
        "explanation": explanation,
        "examples": examples,
        "line_by_line": examples[0].get("walkthrough") if examples else [],
        "common_errors": errors,
        "best_practices": practices,
        "summary": legacy.get("summary")
        or [definition or title, "Fais l'exercice", "Passe le quiz de leçon"],
        "guided_exercise": guided,
        "autonomous_exercise": auto,
        "checkpoint_question": question,
        "exam_tips": legacy.get("exam_tips") or [],
    }
    return narrative
