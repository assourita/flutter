"""
Transforme une leçon (pack / knowledge_base) en cours narratif
style « Jour 2 — fonctions, collections, POO ».

Anti-répétition : le titre long n'est pas recollé partout ;
le hook n'est pas recopié dans le chapitre 1 ;
les pratiques ne sont pas doublées sous le tableau d'erreurs.
"""

from __future__ import annotations

import re
from typing import Any

from courses.example_narrator import narrate_example


def _paras(text: str) -> list[str]:
    chunks = [
        p.strip()
        for p in re.split(
            r"\n\s*\n|(?<=\.)\s+(?=[A-ZÀÂÄÉÈÊËÎÏÔÙÛÜÇ«])",
            text or "",
        )
        if p.strip()
    ]
    if len(chunks) <= 1 and text:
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
        if (expr.startswith("'") and expr.endswith("'")) or (
            expr.startswith('"') and expr.endswith('"')
        ):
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


def _concept_label(title: str) -> str:
    """
    Libellé court pour les phrases du cours.
    « Qu'est-ce qu'un langage de programmation ? » → « un langage de programmation »
    « Boucle for » → « la boucle for »
    """
    t = (title or "").strip()
    m = re.match(r"(?is)^qu['’]est-ce qu['’](.+?)\s*\??$", t)
    if m:
        return m.group(1).strip()
    m = re.match(r"(?is)^qu['’]est-ce que\s+(.+?)\s*\??$", t)
    if m:
        return m.group(1).strip()
    m = re.match(r"(?is)^différence entre\s+(.+?)\s*\??$", t)
    if m:
        return f"la différence entre {m.group(1).strip()}"
    m = re.match(r"(?is)^présentation de\s+(.+?)\s*\??$", t)
    if m:
        return m.group(1).strip()
    # Notions techniques courtes : ajouter un article léger si besoin
    if re.match(r"^(if|else|switch|for|while|var|final|const|String|int|bool)\b", t):
        return t
    if len(t.split()) <= 4:
        return t
    return t


def _is_question_title(title: str) -> bool:
    return (title or "").strip().endswith("?")


def _de(concept: str) -> str:
    """Article contracté : un → d'un, le → du, etc."""
    c = (concept or "").strip()
    if c.startswith(("un ", "une ")):
        return "d'" + c
    if c.startswith("le "):
        return "du " + c[3:]
    if c.startswith("la "):
        return "de la " + c[3:]
    if c.startswith("les "):
        return "des " + c[4:]
    if c.startswith("l'"):
        return "de l'" + c[2:]
    return "de " + c


def _default_objectives(concept: str, title: str) -> list[str]:
    if _is_question_title(title):
        return [
            f"Savoir définir {concept} en une phrase claire.",
            "Relier la définition à un mini exemple Dart exécutable.",
            "Être capable d’expliquer la notion à l’oral (examen).",
            "Éviter les confusions fréquentes sur cette notion.",
        ]
    return [
        f"Comprendre à quoi sert {concept} et quand l’utiliser.",
        f"Lire et écrire un exemple minimal avec {concept}.",
        "Expliquer le code à l’oral (examen).",
        "Éviter les erreurs fréquentes liées à cette notion.",
    ]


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
    concept = _concept_label(title)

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
                "title": "Exemple de référence",
                "code": entry["code"],
                "commentary": entry.get("commentary") or "",
                "why": entry.get("why") or "",
                "expected_output": entry.get("code_output") or _guess_result(entry["code"]),
                "walkthrough": [
                    {"line": a, "explanation": b} for a, b in (entry.get("lines") or [])
                ],
            }
        ]
        if entry.get("extra_code"):
            examples.append(
                {
                    "title": "Variante d'entraînement",
                    "code": entry["extra_code"],
                    "commentary": entry.get("extra_commentary") or "",
                    "why": entry.get("extra_why") or "",
                    "expected_output": entry.get("extra_output")
                    or _guess_result(entry["extra_code"]),
                    "walkthrough": [],
                }
            )

    objectives = legacy.get("objectives") or _default_objectives(concept, title)
    # Nettoie d’anciens objectifs qui collaient le titre-question partout
    objectives = [
        re.sub(
            r"«\s*" + re.escape(title) + r"\s*»",
            concept,
            o,
        )
        for o in objectives
    ]

    prerequisites = legacy.get("prerequisites") or [
        f"Avoir lu le début du module « {module_title} » (ou équivalent)."
    ]

    duration = int(legacy.get("estimated_duration_minutes") or 25)

    # Hook = accroche seule (pas toute la leçon). L’analogie va au ch.1.
    intro_paras = _paras(intro)
    if intro_paras:
        hook = intro_paras[0]
        if len(intro_paras) > 1 and len(hook) < 120:
            hook = " ".join(intro_paras[:2])
    else:
        hook = (
            f"Cette leçon clarifie {concept} : définition utile, mini exemple, "
            "et ce qu’on attend à l’oral."
        )

    chapters: list[dict[str, Any]] = []

    # Chapitre 1 — Motivation (SANS recopier le hook)
    why_blocks: list[dict[str, Any]] = []
    leftover = intro_paras[1:] if len(intro_paras) > 1 else []
    # Si le hook a fusionné 2 phrases, ne pas les redonner
    if leftover and hook.startswith(leftover[0][:40]):
        leftover = leftover[1:]
    if len(intro_paras) >= 2 and " ".join(intro_paras[:2]) == hook:
        leftover = intro_paras[2:]

    for p in leftover[:2]:
        if p and p not in hook:
            why_blocks.append({"type": "prose", "text": p})

    if not why_blocks:
        if _is_question_title(title):
            why_blocks.append(
                {
                    "type": "prose",
                    "text": (
                        f"Tu as besoin de {concept} pour formuler des instructions "
                        "que la machine peut vérifier et exécuter — pas pour « parler » "
                        "comme en français."
                    ),
                }
            )
        else:
            why_blocks.append(
                {
                    "type": "prose",
                    "text": (
                        f"Sans maîtriser {concept}, tu bloques vite : "
                        "soit tu recopies sans comprendre, soit tu ne sais pas expliquer ton code."
                    ),
                }
            )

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

    ch1_title = (
        f"Pourquoi parler {_de(concept)} ?"
        if _is_question_title(title)
        else f"Pourquoi {concept} compte"
    )
    chapters.append(
        {
            "number": "1",
            "title": ch1_title,
            "sections": [
                {
                    "id": "1.1",
                    "title": "Le problème concret",
                    "blocks": why_blocks,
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
                        "text": (
                            "Cite 2 termes du tableau et illustre-les avec une ligne de code "
                            "de l’exemple ci-dessous (pas besoin de réciter tout le cours)."
                        ),
                    },
                ],
            }
        )
    if explain_sections:
        chapters.append(
            {
                "number": "2",
                "title": f"Comprendre {concept}",
                "sections": explain_sections,
            }
        )

    # Chapitre 3 — Exemples
    example_sections = []
    for idx, ex in enumerate(examples[:3], start=1):
        if not isinstance(ex, dict) or not ex.get("code"):
            continue
        if idx == 1:
            heading = "Exemple de référence"
        elif "Variante" in (ex.get("title") or "") or "entraînement" in (
            ex.get("title") or ""
        ).lower():
            heading = "Variante d'entraînement"
        else:
            heading = ex.get("title") or f"Variante {idx}"

        blocks = narrate_example(
            title=title,
            code=ex["code"],
            commentary=ex.get("commentary")
            or entry.get("commentary" if idx == 1 else "extra_commentary"),
            why=ex.get("why") or entry.get("why" if idx == 1 else "extra_why"),
            expected_output=ex.get("expected_output") or _guess_result(ex["code"]),
            walkthrough=ex.get("walkthrough")
            if isinstance(ex.get("walkthrough"), list)
            else None,
            example_title=heading,
            variant_index=idx,
        )
        example_sections.append(
            {
                "id": f"3.{idx}",
                "title": heading,
                "blocks": blocks,
            }
        )
    if example_sections:
        chapters.append(
            {
                "number": "3",
                "title": "Exemples expliqués",
                "sections": example_sections,
            }
        )

    # Chapitre 4 — Erreurs (sans redoubler les pratiques déjà dans le tableau)
    habit_blocks: list[dict[str, Any]] = []
    if errors:
        habit_blocks.append(
            {
                "type": "prose",
                "text": (
                    "Ces confusions reviennent souvent à l’oral. "
                    "Pour chaque ligne : sache dire pourquoi c’est faux."
                ),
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
                        else "Relis l’exemple, prédits le résultat, puis corrige.",
                    ]
                    for i, err in enumerate(errors[:8])
                ],
            }
        )
    # Ne pas recopier les mêmes practices en callout « Méthode »
    if practices and len(practices) > len(errors):
        extra = practices[len(errors) : len(errors) + 2]
        if extra:
            habit_blocks.append(
                {
                    "type": "callout",
                    "variant": "tip",
                    "title": "En plus",
                    "text": " · ".join(extra),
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

    # Chapitre 5 — Mise en pratique (consignes concrètes, sans titre-question)
    guided = legacy.get("guided_exercise") or {}
    auto = legacy.get("autonomous_exercise") or {}
    guided_statement = guided.get("statement") or (
        "Reproduis l’exemple de référence, change une seule valeur (texte ou nombre), "
        "exécute, puis explique en une phrase ce qui a changé."
    )
    # Nettoie les anciennes consignes « Reproduis l'exemple de « Qu'est-ce que… » »
    if title in guided_statement or f"« {title} »" in guided_statement:
        guided_statement = (
            "Reproduis l’exemple de référence, change une seule valeur, "
            "exécute, puis explique l’effet observé."
        )
    auto_statement = auto.get("statement") or (
        f"Inventes un mini exemple original autour de {concept}, "
        "sans recopier le cours mot à mot."
    )
    if title in auto_statement or f"« {title} »" in auto_statement:
        auto_statement = (
            f"Écris un mini programme original qui illustre {concept}, "
            "puis explique-le à voix haute en 30 secondes."
        )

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
                            "text": "Écris le code toi-même — même imparfait. La lecture seule ne suffit pas.",
                        },
                        {
                            "type": "exercise",
                            "title": guided.get("title") or "Exercice guidé",
                            "statement": guided_statement,
                            "hint": "Modifie une seule chose à la fois, prédits, puis vérifie.",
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
                            "statement": auto_statement,
                            "hint": question
                            or "Explique ton programme à voix haute en 30 secondes.",
                        }
                    ],
                },
            ],
        }
    )

    # Fiche examen — pas de « Qu'est-ce que « Qu'est-ce que … » ? »
    exam_sheet = []
    if definition:
        exam_sheet.append(
            {
                "question": title.strip()
                if _is_question_title(title)
                else f"Qu'est-ce que {concept} ?",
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
    for tip in (legacy.get("exam_tips") or [])[:3]:
        tip_text = tip
        tip_text = tip_text.replace(f"« {title} »", concept).replace(title, concept)
        if tip_text.lower().startswith("module "):
            tip_text = f"Sois capable d’expliquer {concept} à l’oral avec un mini exemple."
        exam_sheet.append({"question": "Point d'examen", "answer": tip_text})
    if not exam_sheet:
        exam_sheet = [
            {
                "question": f"Explique {concept}",
                "answer": "Donne la définition, un mini exemple, et le résultat attendu.",
            }
        ]

    checklist = [
        f"Je sais définir {concept} sans lire mes notes.",
        "Je sais prédire le résultat de l’exemple de référence.",
        "Je sais expliquer 2–3 lignes de code à l’oral.",
        "J’ai fait l’exercice guidé sans recopier bêtement.",
        "J’ai tenté l’exercice autonome.",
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
            f"Avant la leçon suivante : écris un mini exemple lié à {concept} "
            "et explique-le à voix haute. C’est le vrai test de compréhension."
        ),
        "source": source,
        "introduction": intro,
        "analogy": analogy,
        "definitions": definitions,
        "explanation": explanation,
        "examples": examples,
        "line_by_line": examples[0].get("walkthrough") if examples else [],
        "common_errors": errors,
        "best_practices": practices,
        "summary": legacy.get("summary")
        or [definition or concept, "Fais l'exercice", "Passe le quiz de leçon"],
        "guided_exercise": {
            "title": guided.get("title") or "Exercice guidé",
            "statement": guided_statement,
        },
        "autonomous_exercise": {
            "title": auto.get("title") or "Exercice autonome",
            "statement": auto_statement,
        },
        "checkpoint_question": question,
        "exam_tips": legacy.get("exam_tips") or [],
    }
    return narrative
