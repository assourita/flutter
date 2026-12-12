"""Correction automatique des examens blancs stockés en JSON."""

from __future__ import annotations


def _normalize(value) -> str:
    return str(value).strip().lower().replace(";", "").replace('"', "'")


def grade_exam(exam, answers: dict) -> dict:
    questions = exam.questions or []
    details = []
    score = 0.0
    max_score = 0.0
    skill_stats: dict[str, dict[str, float]] = {}

    for question in questions:
        qid = str(question.get("id"))
        points = float(question.get("points") or 1)
        max_score += points
        skill = question.get("skill") or "Général"
        skill_stats.setdefault(skill, {"earned": 0.0, "total": 0.0})
        skill_stats[skill]["total"] += points

        raw = answers.get(qid, answers.get(question.get("id")))
        expected = question.get("correct_answer")
        qtype = question.get("type", "mcq")
        is_correct = False

        if qtype == "short":
            accepted = question.get("accepted") or [expected]
            normalized_raw = _normalize(raw)
            is_correct = any(_normalize(item) == normalized_raw for item in accepted if item is not None)
        else:
            is_correct = raw == expected

        earned = points if is_correct else 0.0
        if is_correct:
            score += points
            skill_stats[skill]["earned"] += points

        details.append(
            {
                "id": qid,
                "statement": question.get("statement"),
                "correct": is_correct,
                "points": points,
                "earned": earned,
                "expected": expected,
                "given": raw,
                "explanation": question.get("explanation") or "",
                "skill": skill,
            }
        )

    percentage = round((score / max_score) * 100, 1) if max_score else 0.0
    mastered = []
    to_review = []
    for skill, stats in skill_stats.items():
        ratio = (stats["earned"] / stats["total"]) if stats["total"] else 0
        if ratio >= 0.7:
            mastered.append(skill)
        else:
            to_review.append(skill)

    return {
        "score": score,
        "max_score": max_score,
        "percentage": percentage,
        "details": details,
        "analysis": {
            "mastered_skills": mastered,
            "skills_to_review": to_review,
            "skill_stats": skill_stats,
            "summary": (
                "Bonne maîtrise globale."
                if percentage >= 70
                else "Des notions restent à consolider avant l'examen."
            ),
        },
    }
