"""
Dialogue pédagogique des exemples — style cours ChatGPT.

Séquence : scénario concret → code → résultat → décortiquons → à retenir.
"""

from __future__ import annotations

import re
from typing import Any


def _guess_result(code: str) -> str | None:
    prints = re.findall(r"print\((.+?)\);", code or "", flags=re.DOTALL)
    if not prints:
        return None
    lines: list[str] = []
    for expr in prints[:6]:
        expr = " ".join(expr.split())
        if (expr.startswith("'") and expr.endswith("'")) or (
            expr.startswith('"') and expr.endswith('"')
        ):
            lines.append(expr[1:-1])
        elif "$" in expr or "${" in expr:
            # Essaie une interpolation simple pour les littéraux évidents
            preview = expr
            for name, val in re.findall(
                r"""(?:const|final|var)\s+(\w+)\s*=\s*['"]([^'"]+)['"]""",
                code,
            ):
                preview = preview.replace(f"${name}", val).replace(f"${{{name}}}", val)
            for name, val in re.findall(
                r"""(?:const|final|var|int|double)\s+(\w+)\s*=\s*(\d+(?:\.\d+)?)""",
                code,
            ):
                preview = preview.replace(f"${name}", val).replace(f"${{{name}}}", val)
            if preview != expr and "$" not in preview:
                lines.append(preview.strip("'\""))
            else:
                lines.append(f"(interpolation) {expr}")
        else:
            # Expressions arithmétiques simples
            simple = re.fullmatch(r"[\d\s\+\-\*/\(\)\.]+", expr)
            if simple:
                try:
                    lines.append(str(eval(expr)))  # noqa: S307 — code pédagogique contrôlé
                except Exception:
                    lines.append(expr)
            else:
                lines.append(expr)
    return "\n".join(lines) if lines else None


def _code_kind(code: str) -> str:
    if re.search(r"\bclass\s+\w+", code):
        return "class"
    if re.search(r"\b(?:Future|async|await)\b", code):
        return "async"
    if "setState" in code or "StatefulWidget" in code or "StatelessWidget" in code:
        return "flutter_state"
    if any(w in code for w in ("Scaffold(", "MaterialApp(", "Column(", "Row(", "Text(")):
        return "flutter_ui"
    if re.search(r"\bMap\s*<", code) or re.search(r"\{\s*['\"]\w+['\"]\s*:", code):
        return "map"
    if re.search(r"\bSet\s*<", code) or re.search(r"\{\s*['\"][^'\"]+['\"]\s*,", code):
        return "set"
    if re.search(r"\bList\s*<", code) or re.search(r"=\s*\[", code):
        return "list"
    if re.search(r"\bfor\s*\(", code) or re.search(r"\bwhile\s*\(", code):
        return "loop"
    if re.search(r"\bif\s*\(", code):
        return "condition"
    if re.search(
        r"^\s*(?:void|int|double|String|bool|Future|dynamic|[A-Z]\w*)\s+\w+\s*\(",
        code,
        flags=re.M,
    ):
        return "function"
    return "general"


def _scenario(title: str, code: str, kind: str, variant_index: int) -> str:
    """Texte avant le code — ton prof, concret, comme ChatGPT."""
    if variant_index > 1:
        return (
            f"Voici une variante pour t’entraîner sur « {title} ». "
            "Lis d’abord le code, prédits le résultat à voix haute, "
            "puis compare avec la sortie ci-dessous. "
            "L’objectif n’est pas de recopier : c’est de comprendre ce qui change."
        )

    templates = {
        "function": (
            f"Imagine que tu dois refaire plusieurs fois le même calcul ou la même action "
            f"dans ton programme. Sans « {title} », tu copierais les mêmes lignes encore et encore — "
            "et au moindre changement, tu risquerais d’oublier une copie. "
            "Une fonction permet d’écrire la logique une seule fois, puis de l’appeler "
            "avec des valeurs différentes. Regarde cet exemple minimal."
        ),
        "class": (
            f"Tu veux représenter plusieurs entités du même type (étudiants, produits, écrans…). "
            f"Sans classe, tu multiplierais des variables isolées difficiles à faire évoluer. "
            f"« {title} » te donne un modèle : la classe décrit la structure, "
            "et chaque objet est une instance concrète. Voici un exemple pour le voir clairement."
        ),
        "list": (
            "Tu dois stocker plusieurs valeurs dans un ordre précis : notes, noms, messages… "
            "Créer une variable par élément devient vite ingérable. "
            f"Avec « {title} », tu regroupes tout dans une seule collection ordonnée. "
            "Observe comment on crée la liste, on lit un élément, puis on l’affiche."
        ),
        "set": (
            "Parfois tu veux une collection **sans doublons** : villes uniques, tags distincts… "
            f"C’est exactement le rôle de « {title} ». "
            "Regarde ce qui se passe quand on tente d’ajouter deux fois la même valeur."
        ),
        "map": (
            "Tu as besoin d’associer une clé à une valeur : nom → âge, id → profil… "
            f"« {title} » (une Map) stocke ces paires. "
            "Dans l’exemple, tu verras comment écrire une Map, lire une clé, puis afficher le résultat."
        ),
        "condition": (
            "Ton programme doit choisir : admis ou ajourné, vrai ou faux, branche A ou branche B. "
            f"« {title} » te permet de tester une condition et d’exécuter seulement le bon bloc. "
            "Suis l’exemple et prédits quelle branche s’exécute avant de regarder le résultat."
        ),
        "loop": (
            "Tu dois répéter une action plusieurs fois : afficher chaque note, parcourir une liste… "
            f"« {title} » évite de recopier le même code. "
            "Dans l’exemple, compte mentalement combien de tours auront lieu, puis vérifie."
        ),
        "async": (
            "Certaines opérations prennent du temps (réseau, fichier, délai). "
            f"Avec « {title} », tu attends le résultat sans bloquer toute la logique de façon confuse. "
            "Lis l’ordre des instructions : le `await` change vraiment la chronologie."
        ),
        "flutter_ui": (
            "En Flutter, l’interface est un arbre de widgets. "
            f"« {title} » montre comment composer cet arbre : parent, enfants, propriétés. "
            "Même sans émulateur ici, tu dois savoir expliquer ce que construit chaque ligne."
        ),
        "flutter_state": (
            "L’écran doit réagir quand une donnée change (compteur, formulaire…). "
            f"« {title} » illustre le lien entre état et reconstruction de l’UI. "
            "Repère où l’état change et ce que cela implique pour l’affichage."
        ),
        "general": (
            f"Voici un exemple concret pour comprendre « {title} ». "
            "Ne te contente pas de le lire en diagonale : "
            "identifie les données, le traitement, puis ce qui s’affiche. "
            "Ensuite on va le décortiquer pièce par pièce."
        ),
    }
    return templates.get(kind, templates["general"])


def _retain(title: str, kind: str, code: str, variant_index: int) -> str:
    if variant_index > 1:
        return (
            f"Si tu changes une valeur dans cet exemple de « {title} », "
            "tu dois pouvoir prédire le nouveau résultat avant de l’exécuter."
        )
    mapping = {
        "function": (
            f"Une fonction liée à « {title} » reçoit des arguments, exécute un traitement, "
            "et peut renvoyer un résultat avec `return` — tu l’appelles autant de fois que nécessaire."
        ),
        "class": (
            f"Pour « {title} » : la classe est le modèle, l’objet est l’instance. "
            "Le constructeur initialise les champs au moment de la création."
        ),
        "list": (
            "Dans une List, le premier élément a l’indice 0. "
            f"Retiens aussi `add`, `length` et le parcours — essentiels pour « {title} »."
        ),
        "set": (
            "Un Set ignore les doublons. "
            f"Utilise-le pour « {title} » dès que l’unicité compte plus que l’ordre strict."
        ),
        "map": (
            "Une Map associe clé → valeur. "
            f"Pour « {title} », tu accèdes aux données avec `map[clé]`, pas avec un indice numérique."
        ),
        "condition": (
            f"Avec « {title} », seule la branche dont la condition est vraie s’exécute. "
            "À l’examen, prédits toujours le chemin avant d’expliquer le code."
        ),
        "loop": (
            f"Pour « {title} », sache dire : valeur de départ, condition d’arrêt, mise à jour, "
            "et ce que fait le corps à chaque tour."
        ),
        "async": (
            f"Dans « {title} », `await` attend la fin d’un Future. "
            "Sans lui, tu manipules une promesse, pas encore la valeur finale."
        ),
        "flutter_ui": (
            f"Pour « {title} », explique l’arbre : quel widget parent, quels enfants, "
            "quelles propriétés (padding, text, color…)."
        ),
        "flutter_state": (
            f"Pour « {title} », `setState` signale un changement d’état et demande le rebuild de l’UI."
        ),
        "general": (
            f"À l’examen, explique « {title} » en trois temps : données → traitement → résultat observé."
        ),
    }
    text = mapping.get(kind, mapping["general"])
    # Ancre au code si on détecte un nom de fonction/classe
    m = re.search(r"\b(?:void|int|double|String|bool|[A-Z]\w*)\s+(\w+)\s*\(", code)
    if m and kind == "function":
        text = (
            f"La fonction `{m.group(1)}` illustre « {title} » : "
            "paramètres en entrée, logique au milieu, résultat (ou effet) en sortie."
        )
    m = re.search(r"\bclass\s+(\w+)", code)
    if m and kind == "class":
        text = (
            f"La classe `{m.group(1)}` est le modèle ; "
            f"`{m.group(1)}(...)` crée un objet concret — c’est le cœur de « {title} »."
        )
    return text


def _decomposition_rows(code: str, walkthrough: list[dict] | None = None) -> list[list[str]]:
    """Tableau Élément | Signification — pièces pédagogiques du code réel."""
    rows: list[list[str]] = []
    seen: set[str] = set()

    def add(element: str, meaning: str) -> None:
        key = element.strip()
        if not key or key in seen:
            return
        seen.add(key)
        rows.append([key, meaning])

    # import
    for m in re.finditer(r"import\s+['\"]([^'\"]+)['\"]", code):
        add(f"import '{m.group(1)}'", "Importe la bibliothèque nécessaire avant d’utiliser ses symboles.")

    # class
    m = re.search(r"class\s+(\w+)(?:\s+extends\s+(\w+))?", code)
    if m:
        if m.group(2):
            add(
                f"class {m.group(1)} extends {m.group(2)}",
                f"Déclare la classe `{m.group(1)}` qui hérite de `{m.group(2)}` (réutilise son comportement).",
            )
        else:
            add(f"class {m.group(1)}", f"Déclare le modèle `{m.group(1)}` : structure + comportements réutilisables.")

    # fields
    for m in re.finditer(
        r"^\s*(String|int|double|bool|List<[^>]+>|Map<[^>]+>|Set<[^>]+>|[A-Z]\w*\??)\s+(\w+)\s*;",
        code,
        flags=re.M,
    ):
        add(f"{m.group(1)} {m.group(2)}", f"Champ `{m.group(2)}` de type `{m.group(1)}` propre à chaque objet.")

    # constructor This.x
    m = re.search(r"([A-Z]\w*)\s*\(([^)]*this\.[^)]*)\)", code)
    if m:
        add(
            f"{m.group(1)}({m.group(2).strip()})",
            "Constructeur : à la création de l’objet, il initialise les champs avec les arguments reçus.",
        )

    # function signatures (non main)
    for m in re.finditer(
        r"^\s*(?:static\s+)?(void|int|double|String|bool|dynamic|Future(?:<[^>]+>)?|[A-Z]\w*)\s+"
        r"(\w+)\s*\(([^)]*)\)\s*(?:async\s*)?(?:\{|=>)",
        code,
        flags=re.M,
    ):
        ret, name, params = m.group(1), m.group(2), m.group(3).strip()
        if name == "main":
            add("void main()", "Point d’entrée : Dart commence toujours l’exécution ici.")
            continue
        if ret == "void":
            add(
                f"void {name}({params})",
                f"Fonction `{name}` : exécute une action, ne renvoie pas de valeur utile.",
            )
        else:
            add(
                f"{ret} {name}({params})",
                f"Fonction `{name}` : reçoit `{params or '…'}`, traite, renvoie un `{ret}`.",
            )

    # arrow
    m = re.search(r"(\w+)\s*\([^)]*\)\s*=>\s*([^;]+);", code)
    if m and m.group(1) != "builder":
        add(
            f"{m.group(1)}(...) => ...",
            f"Forme fléchée : version courte qui calcule directement `{m.group(2).strip()}`.",
        )

    # return
    m = re.search(r"return\s+([^;]+);", code)
    if m:
        add(f"return {m.group(1).strip()}", "Renvoie ce résultat à l’appelant et termine la fonction.")

    # named/optional params hints
    if "required " in code:
        add("required ...", "Paramètre nommé obligatoire : tu dois le fournir à l’appel.")
    if re.search(r"\[[^\]]+\]", code) and "List" not in code.split("[")[0][-10:]:
        add("[paramètre]", "Paramètre positionnel optionnel (peut être omis).")
    if re.search(r"\{[^}]*required|\{[^}]*\w+\s*=", code):
        add("{nom: valeur}", "Paramètres nommés : l’appel cite les noms → code plus lisible (très Flutter).")

    # collections ops
    if ".add(" in code:
        add(".add(...)", "Ajoute un élément à la collection.")
    if ".remove(" in code:
        add(".remove(...)", "Retire un élément de la collection.")
    if ".length" in code:
        add(".length", "Nombre d’éléments dans la collection.")
    if "for (" in code or "for(" in code:
        add("for (...)", "Boucle : répète le corps tant que la condition d’arrêt n’est pas atteinte.")
    if re.search(r"\bif\s*\(", code):
        add("if (...)", "Test conditionnel : le bloc suivant ne s’exécute que si la condition est vraie.")
    if "else" in code:
        add("else", "Branche alternative : s’exécute seulement si le `if` était faux.")

    # print / runApp / setState
    if "print(" in code:
        add("print(...)", "Affiche une valeur dans la console pour observer le comportement.")
    if "runApp(" in code:
        add("runApp(...)", "Démarre l’application Flutter avec le widget racine.")
    if "setState(" in code:
        add("setState(() { ... })", "Signale un changement d’état et demande à Flutter de reconstruire l’UI.")
    if "Navigator.push" in code:
        add("Navigator.push(...)", "Empile un nouvel écran sur la pile de navigation.")

    # Fallback: use walkthrough if still thin
    if len(rows) < 3 and walkthrough:
        for step in walkthrough[:8]:
            if isinstance(step, dict) and step.get("line") and step.get("explanation"):
                add(str(step["line"])[:80], str(step["explanation"]))

    # Absolute fallback: first meaningful lines
    if len(rows) < 2:
        for raw in code.splitlines():
            s = raw.strip()
            if not s or s in {"{", "}"}:
                continue
            add(s[:80], "Étape importante de cet exemple : explique son rôle à l’oral en une phrase.")
            if len(rows) >= 5:
                break

    return rows[:12]


def narrate_example(
    *,
    title: str,
    code: str,
    commentary: str | None = None,
    why: str | None = None,
    expected_output: str | None = None,
    walkthrough: list[dict] | None = None,
    example_title: str | None = None,
    variant_index: int = 1,
) -> list[dict[str, Any]]:
    """
    Retourne les blocs pédagogiques d'un exemple :
    prose scénario → code(+résultat) → prose décortiquons → table → callout à retenir.
    """
    kind = _code_kind(code)
    result = expected_output or _guess_result(code)

    # 1) Scénario avant code
    scenario = _scenario(title, code, kind, variant_index)
    # Si un commentary pack est déjà riche et non générique, on l'intègre après le scénario
    blocks: list[dict[str, Any]] = [{"type": "prose", "text": scenario}]
    if commentary and len(commentary.strip()) > 60 and "Regarde cet exemple" not in commentary:
        # Garde seulement la partie utile, sans les slogans Code Lab
        cleaned = re.sub(
            r"(Méthode\s*:.*|Référence\s*:.*|Variante examen\s*:.*)$",
            "",
            commentary.strip(),
            flags=re.I | re.S,
        ).strip()
        if cleaned and cleaned not in scenario:
            blocks.append({"type": "prose", "text": cleaned})
    elif why and len(why.strip()) > 40:
        blocks.append({"type": "prose", "text": why.strip()})

    # 2) Code + résultat
    blocks.append(
        {
            "type": "code",
            "title": example_title or (f"Exemple {variant_index}"),
            "code": code,
            "result": result,
        }
    )

    # 3) Décortiquons
    rows = _decomposition_rows(code, walkthrough)
    blocks.append(
        {
            "type": "prose",
            "text": (
                "Décortiquons ce code. Chaque ligne a un rôle précis : "
                "si tu sais l’expliquer, tu sauras le reconstruire à l’examen."
            ),
        }
    )
    blocks.append(
        {
            "type": "table",
            "headers": ["Élément", "Signification"],
            "rows": rows,
            "caption": "Décortiquons",
        }
    )

    # 4) À retenir
    blocks.append(
        {
            "type": "callout",
            "variant": "remember",
            "title": "À retenir",
            "text": _retain(title, kind, code, variant_index),
        }
    )

    return blocks
