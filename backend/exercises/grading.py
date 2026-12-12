"""Correction automatique simple basée sur des tests déclaratifs."""

from __future__ import annotations


def _contains(code: str, value: str) -> bool:
    return value.lower() in code.lower()


def evaluate_exercise(code: str, test_cases: list[dict], hints: list[str] | None = None) -> dict:
    tests: list[dict] = []
    passed_count = 0

    for case in test_cases or []:
        case_type = case.get("type", "contains")
        label = case.get("label") or case.get("id") or "Test"
        value = case.get("value")
        ok = False

        if case_type == "contains":
            ok = _contains(code, str(value))
        elif case_type == "not_contains":
            ok = not _contains(code, str(value))
        elif case_type == "contains_any":
            values = value if isinstance(value, list) else [value]
            ok = any(_contains(code, str(item)) for item in values)
        elif case_type == "contains_all":
            values = value if isinstance(value, list) else [value]
            ok = all(_contains(code, str(item)) for item in values)
        else:
            ok = False

        if ok:
            passed_count += 1
        tests.append(
            {
                "id": case.get("id"),
                "label": label,
                "passed": ok,
                "expected": value,
            }
        )

    total = len(tests)
    score = round((passed_count / total) * 100, 1) if total else 0.0
    passed = total > 0 and passed_count == total

    if passed:
        feedback = "Bravo : tous les critères automatiques sont validés. Compare aussi avec la correction détaillée."
    elif passed_count == 0:
        feedback = "Aucun critère validé pour l'instant. Relis l'énoncé et utilise un indice."
    else:
        feedback = (
            f"{passed_count}/{total} critères validés. "
            "Corrige les points échoués puis soumets à nouveau."
        )

    next_hint = ""
    if not passed and hints:
        next_hint = hints[min(passed_count, len(hints) - 1)]

    return {
        "status": "passed" if passed else "failed",
        "tests": tests,
        "passed_count": passed_count,
        "total": total,
        "score": score,
        "passed": passed,
        "feedback": feedback,
        "hint": next_hint,
    }
