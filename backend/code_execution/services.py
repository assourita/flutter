"""
Isolated Dart execution helper.

- Runs user code via local `dart` CLI in a temporary directory.
- Never executes code inside the Django process.
- Adds light pedagogical hints for common errors.
"""

from __future__ import annotations

import re
import shutil
import subprocess
import tempfile
import time
from pathlib import Path

from .models import CodeRun
from .templates_data import DART_TEMPLATES


MAX_SOURCE_CHARS = 20_000
DEFAULT_TIMEOUT = 8


def list_templates() -> list[dict]:
    return [
        {
            "id": item["id"],
            "title": item["title"],
            "description": item["description"],
            "topic": item["topic"],
            "source": item["source"],
        }
        for item in DART_TEMPLATES
    ]


def get_template(template_id: str) -> dict | None:
    for item in DART_TEMPLATES:
        if item["id"] == template_id:
            return item
    return None


def prepare_source(source: str) -> tuple[str, list[str]]:
    """Normalize source and return warnings."""
    warnings: list[str] = []
    cleaned = source.replace("\r\n", "\n").strip()
    if not cleaned:
        return cleaned, ["Le code est vide."]

    if len(cleaned) > MAX_SOURCE_CHARS:
        cleaned = cleaned[:MAX_SOURCE_CHARS]
        warnings.append("Code tronqué : limite de taille atteinte.")

    if "void main(" not in cleaned and "main(" not in cleaned:
        warnings.append(
            "Aucune fonction main() détectée. Ajoute un point d'entrée, "
            "par exemple: void main() { ... }"
        )
        cleaned = f"{cleaned}\n\nvoid main() {{\n  // Point d'entrée ajouté automatiquement\n}}\n"
        warnings.append("Un main() vide a été ajouté pour permettre l'exécution.")

    return cleaned, warnings


def pedagogical_hint(stderr: str) -> str:
    text = stderr.lower()
    hints: list[str] = []

    if "undefined_identifier" in text or "isn't defined" in text:
        hints.append("Indice: un nom est inconnu. Vérifie l'orthographe et la portée de la variable/fonction.")
    if "a value of type" in text or "type" in text and "can't be assigned" in text:
        hints.append("Indice: conflit de type. Vérifie int/String/bool/double et les conversions.")
    if "null" in text:
        hints.append("Indice: problème de null safety. Regarde String?, ??, ?. et !.")
    if "expected" in text and ";" in text:
        hints.append("Indice: il manque peut-être un point-virgule ou une accolade.")
    if "const" in text:
        hints.append("Indice: une expression const doit être connue à la compilation (pas DateTime.now()).")
    if "not a constant expression" in text:
        hints.append("Indice: utilise final au lieu de const si la valeur est calculée à l'exécution.")

    if not hints:
        return ""
    return "\n".join(hints)


def run_dart_code(source: str, timeout_seconds: int = DEFAULT_TIMEOUT) -> dict:
    prepared, warnings = prepare_source(source)
    if not prepared:
        return {
            "status": CodeRun.Status.ERROR,
            "stdout": "",
            "stderr": "Code vide.",
            "duration_ms": 0,
            "warnings": warnings,
            "hint": "",
        }

    dart_bin = shutil.which("dart")
    if not dart_bin:
        return {
            "status": CodeRun.Status.ERROR,
            "stdout": "",
            "stderr": (
                "Le runtime Dart n'est pas disponible sur ce serveur. "
                "Installe le SDK Dart (Flutter inclut dart) puis relance le backend."
            ),
            "duration_ms": 0,
            "warnings": warnings,
            "hint": "Vérifie que `dart` est dans le PATH Windows.",
        }

    with tempfile.TemporaryDirectory(prefix="fls_dart_") as tmp:
        file_path = Path(tmp) / "main.dart"
        file_path.write_text(prepared, encoding="utf-8")
        started = time.perf_counter()
        try:
            completed = subprocess.run(
                [dart_bin, "run", str(file_path)],
                capture_output=True,
                text=True,
                timeout=timeout_seconds,
                cwd=tmp,
                check=False,
            )
            duration_ms = int((time.perf_counter() - started) * 1000)
            stderr = completed.stderr or ""
            stdout = completed.stdout or ""
            # Soften noisy VM info lines for beginners when success.
            if completed.returncode == 0:
                stderr = "\n".join(
                    line
                    for line in stderr.splitlines()
                    if not re.search(r"info|warning •", line, re.I)
                )
                return {
                    "status": CodeRun.Status.SUCCESS,
                    "stdout": stdout,
                    "stderr": stderr,
                    "duration_ms": duration_ms,
                    "warnings": warnings,
                    "hint": "",
                    "prepared_source": prepared,
                }

            hint = pedagogical_hint(stderr)
            return {
                "status": CodeRun.Status.ERROR,
                "stdout": stdout,
                "stderr": stderr or f"Exit code {completed.returncode}",
                "duration_ms": duration_ms,
                "warnings": warnings,
                "hint": hint,
                "prepared_source": prepared,
            }
        except subprocess.TimeoutExpired as exc:
            duration_ms = int((time.perf_counter() - started) * 1000)
            return {
                "status": CodeRun.Status.TIMEOUT,
                "stdout": (exc.stdout or "") if isinstance(exc.stdout, str) else "",
                "stderr": f"Exécution interrompue après {timeout_seconds}s (possible boucle infinie).",
                "duration_ms": duration_ms,
                "warnings": warnings,
                "hint": "Vérifie tes boucles for/while et leurs conditions d'arrêt.",
                "prepared_source": prepared,
            }
