"""
Dialogue pédagogique des exemples — style cours ChatGPT.

Séquence : scénario concret → code → résultat → décortiquons → à retenir.
"""

from __future__ import annotations

import re
from typing import Any


def _literal_bindings(code: str) -> dict[str, str]:
    bindings: dict[str, str] = {}
    for name, val in re.findall(
        r"""(?:const|final|var|int|double|String|num)\s+(\w+)\s*=\s*['"]([^'"]*)['"]""",
        code,
    ):
        bindings[name] = val
    for name, val in re.findall(
        r"""(?:const|final|var|int|double|num)\s+(\w+)\s*=\s*(-?\d+(?:\.\d+)?)""",
        code,
    ):
        bindings[name] = val
    for name, val in re.findall(
        r"""(?:const|final|var|bool)\s+(\w+)\s*=\s*(true|false)""",
        code,
    ):
        bindings[name] = val
    return bindings


def _resolve_print_expr(expr: str, bindings: dict[str, str], code: str) -> str | None:
    expr = " ".join(expr.split()).strip()
    if (expr.startswith("'") and expr.endswith("'")) or (
        expr.startswith('"') and expr.endswith('"')
    ):
        return expr[1:-1]

    if "$" in expr:
        preview = expr.strip("'\"")
        for name, val in bindings.items():
            preview = preview.replace(f"${{{name}}}", val).replace(f"${name}", val)
        if "$" not in preview:
            return preview
        m_assign = re.search(
            r"""(?:const|final|var|int|double|num)\s+(\w+)\s*=\s*(\w+)\s*([+\-*/])\s*(\w+)""",
            code,
        )
        if m_assign:
            dest, left, op, right = m_assign.groups()
            if left in bindings and right in bindings:
                try:
                    a, b = float(bindings[left]), float(bindings[right])
                    result = {"+": a + b, "-": a - b, "*": a * b, "/": a / b}[op]
                    if result == int(result):
                        result = int(result)
                    preview = preview.replace(f"${{{dest}}}", str(result)).replace(
                        f"${dest}", str(result)
                    )
                except Exception:
                    pass
        if "$" not in preview:
            return preview
        return None

    if re.fullmatch(r"[\d\s\+\-\*/\(\)\.]+", expr):
        try:
            return str(eval(expr))  # noqa: S307
        except Exception:
            return expr

    if re.fullmatch(r"[A-Za-z_]\w*", expr) and expr in bindings:
        return bindings[expr]
    return expr


def _active_print_exprs(code: str) -> list[str]:
    m = re.search(
        r"""if\s*\(\s*(\w+)\s*(>=|<=|==|!=|>|<)\s*(-?\d+(?:\.\d+)?)\s*\)\s*\{"""
        r"""\s*print\((['\"][^'\"]*['\"])\);\s*\}"""
        r"""\s*else\s*\{\s*print\((['\"][^'\"]*['\"])\);\s*\}""",
        code,
        flags=re.DOTALL,
    )
    if m:
        name, op, right, then_expr, else_expr = m.groups()
        bindings = _literal_bindings(code)
        if name in bindings:
            try:
                left = float(bindings[name])
                right_v = float(right)
                ok = {
                    ">=": left >= right_v,
                    "<=": left <= right_v,
                    "==": left == right_v,
                    "!=": left != right_v,
                    ">": left > right_v,
                    "<": left < right_v,
                }[op]
                return [then_expr if ok else else_expr]
            except Exception:
                pass
    return re.findall(r"print\((.+?)\);", code or "", flags=re.DOTALL)[:6]


def _guess_result(code: str) -> str | None:
    bindings = _literal_bindings(code or "")
    prints = _active_print_exprs(code or "")
    if not prints:
        return None
    lines: list[str] = []
    for expr in prints:
        resolved = _resolve_print_expr(expr, bindings, code or "")
        if resolved is not None:
            lines.append(resolved)
    return "\n".join(lines) if lines else None


def _title_focus(title: str) -> str | None:
    t = (title or "").lower()
    if "qu'est-ce que la programmation" in t:
        return "what_is_programming"
    if "langage de programmation" in t:
        return "what_is_language"
    if "présentation de dart" in t or t == "dart":
        return "dart_intro"
    if "présentation de flutter" in t:
        return "flutter_intro"
    if "différence entre dart et flutter" in t:
        return "dart_vs_flutter"
    if "structure d'un programme" in t:
        return "program_structure"
    if "première exécution" in t or "installation" in t:
        return "getting_started"
    return None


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

    # Fonction nommée hors main uniquement — void main() seul n'est pas « une leçon fonctions »
    named = re.findall(
        r"^\s*(?:static\s+)?(?:void|int|double|String|bool|Future|dynamic|[A-Z]\w*)\s+(\w+)\s*\(",
        code,
        flags=re.M,
    )
    if any(name != "main" for name in named):
        return "function"
    return "general"


def _is_slogan_commentary(text: str) -> bool:
    low = text.lower()
    markers = (
        "méthode :",
        "variante examen",
        "inspiré de",
        "code lab",
        "à voix haute",
        "distingue ce qui est immuable",
        "exemple de référence pour",
        "exemple concret pour",
        "variante examen pour",
        "même idée sous une autre forme",
        "preuve observable",
        "sujet d’examen",
        "sujet d'examen",
        "sans recopier l’exemple",
        "sans recopier l'exemple",
        "change une valeur et prédits",
    )
    return any(m in low for m in markers)


def what_code_does(
    title: str,
    code: str,
    *,
    commentary: str | None = None,
    variant_index: int = 1,
) -> str:
    """Narration « Ce que fait ce code » — décrit le comportement réel, pas un slogan."""
    raw = (commentary or "").strip()
    if raw and len(raw) > 50 and not _is_slogan_commentary(raw):
        return raw

    bindings = _literal_bindings(code)
    result = _guess_result(code)
    kind = _code_kind(code)
    focus = _title_focus(title)

    if focus == "what_is_programming":
        if "if" in code:
            return (
                "Le programme lit une valeur, teste une condition, puis affiche un seul message. "
                f"Ici le résultat observé est : « {result or '…'} ». "
                "L’autre branche existe dans le code, mais elle ne s’exécute pas avec ces valeurs."
            )
        return (
            "Le programme suit trois étapes : il fixe des données d’entrée, "
            "fait un calcul (traitement), puis affiche le résultat. "
            f"Avec les valeurs de l’exemple, la console montre : « {result or '…'} »."
        )

    parts: list[str] = []

    if bindings:
        shown = ", ".join(f"`{k}` = {v}" for k, v in list(bindings.items())[:4])
        parts.append(f"Au départ, on a {shown}.")

    if kind == "condition" or re.search(r"\bif\s*\(", code):
        m = re.search(r"if\s*\(([^)]+)\)", code)
        cond = m.group(1).strip() if m else "…"
        parts.append(
            f"Ensuite le `if ({cond})` choisit une seule branche."
        )
    elif kind == "loop":
        parts.append("Ensuite une boucle répète le corps tant que la condition reste vraie.")
    elif kind == "function":
        m = re.search(
            r"^\s*(?:void|int|double|String|bool|[A-Z]\w*)\s+(\w+)\s*\(([^)]*)\)",
            code,
            flags=re.M,
        )
        if m and m.group(1) != "main":
            parts.append(
                f"La fonction `{m.group(1)}` reçoit `{m.group(2).strip() or '…'}`, "
                "traite, puis renvoie ou affiche un résultat."
            )
    elif kind == "class":
        m = re.search(r"class\s+(\w+)", code)
        if m:
            parts.append(
                f"On définit la classe `{m.group(1)}`, on crée un objet, puis on utilise ses membres."
            )
    elif kind in {"list", "set", "map"}:
        parts.append("On construit une collection, on la lit ou on la modifie, puis on observe l’effet.")
    elif kind in {"flutter_ui", "flutter_state"}:
        parts.append("On compose des widgets (et éventuellement un état) pour décrire l’écran.")
    else:
        parts.append("Le corps de `main` enchaîne les instructions dans l’ordre.")

    if result:
        parts.append(f"À la fin, on observe : « {result} ».")
    elif "print(" in code:
        parts.append("Les `print` montrent le comportement dans la console.")

    if variant_index > 1:
        parts.append("Compare avec l’exemple de référence : ce qui change, c’est surtout les valeurs ou la décision.")

    return " ".join(parts) if parts else (
        f"Ce code illustre « {title} » en exécutant des instructions dans l’ordre, "
        "jusqu’à un effet visible (souvent un `print`)."
    )


def why_this_example(
    title: str,
    code: str,
    *,
    why: str | None = None,
    variant_index: int = 1,
) -> str:
    """Narration « Pourquoi cet exemple » — intention pédagogique concrète."""
    raw = (why or "").strip()
    if raw and len(raw) > 40 and not _is_slogan_commentary(raw):
        return raw

    focus = _title_focus(title)
    kind = _code_kind(code)

    if focus == "what_is_programming":
        if variant_index > 1:
            return (
                "Pour montrer qu’un programme ne se limite pas à calculer : "
                "il peut aussi décider. Tu dois prédire quelle branche s’exécute."
            )
        return (
            "Pour rendre visible le schéma de toute programmation : "
            "entrée → traitement → sortie. Sans ça, « programmer » reste un mot vague."
        )

    if focus == "what_is_language":
        if variant_index > 1:
            return (
                "Pour ancrer qu’une faute de syntaxe n’est pas « un détail » : "
                "sans `;` (ou avec un mot-clé inventé), rien ne s’exécute."
            )
        return (
            "Pour voir la forme minimale d’un programme Dart valide : "
            "point d’entrée, instruction, effet observable — sans jargon inutile."
        )

    if focus in {"dart_intro", "program_structure", "getting_started"}:
        return (
            "Pour ancrer le squelette minimal d’un programme Dart : "
            "`main`, déclarations, instructions, puis un résultat observable."
        )

    if focus == "dart_vs_flutter":
        return "Pour séparer clairement le langage (Dart) du framework UI (Flutter)."

    if focus == "flutter_intro":
        return "Pour relier chaque ligne à un élément d’interface (l’arbre de widgets)."

    if variant_index > 1:
        return (
            f"Pour t’entraîner à adapter « {title} » : "
            "mêmes idées, autres valeurs — tu dois prédire le nouvel effet."
        )

    by_kind = {
        "function": (
            f"Pour voir « {title} » en action : une logique écrite une fois, "
            "réutilisée via un appel avec des arguments."
        ),
        "class": (
            f"Pour concrêtiser « {title} » : modèle (classe) puis instance (objet) utilisable."
        ),
        "list": f"Pour manipuler plusieurs valeurs ordonnées — cœur de « {title} ».",
        "set": f"Pour comprendre l’unicité des éléments dans « {title} ».",
        "map": f"Pour associer clé → valeur, typique de « {title} ».",
        "condition": (
            f"Pour entraîner le raisonnement de « {title} » : "
            "évaluer la condition, puis ne suivre qu’une branche."
        ),
        "loop": f"Pour compter les tours et prédire le résultat de « {title} ».",
        "async": f"Pour clarifier l’ordre d’exécution avec `await` dans « {title} ».",
        "flutter_ui": f"Pour lire l’arbre de widgets de « {title} » sans te perdre.",
        "flutter_state": f"Pour lier changement d’état et rebuild dans « {title} ».",
        "general": (
            f"Pour transformer « {title} » en quelque chose de testable : "
            "des données, un traitement, un résultat que tu peux expliquer."
        ),
    }
    return by_kind.get(kind, by_kind["general"])


def _scenario(title: str, code: str, kind: str, variant_index: int) -> str:
    """Texte avant le code — ton prof, concret, comme ChatGPT."""
    focus = _title_focus(title)

    if focus == "what_is_programming":
        if variant_index > 1:
            return (
                "Même idée, avec une décision en plus. "
                "Un programme lit des données, choisit une branche, puis produit un effet visible. "
                "Prédits quelle branche s’exécute avant de regarder le résultat."
            )
        return (
            "Programmer, ce n’est pas « parler à l’ordinateur » en français. "
            "C’est écrire une suite d’instructions sans ambiguïté : "
            "des données d’entrée, un traitement, une sortie observable. "
            "Voici un mini-programme Dart qui suit exactement ce schéma."
        )

    if focus == "what_is_language":
        if variant_index > 1:
            return (
                "Ici on insiste sur la rigueur : une variable, un `print`, "
                "et un commentaire qui montre une erreur typique (point-virgule oublié). "
                "Le programme valide s’exécute ; la ligne commentée rappelle ce qui ferait échouer la compilation."
            )
        return (
            "Un langage n’accepte pas le flou : chaque mot-clé (`void`, `main`, `print`) "
            "a un rôle fixe. Change une lettre et le fichier ne démarre plus. "
            "Observe d’abord la forme du programme, ensuite le texte affiché."
        )

    if focus in {"dart_intro", "program_structure", "getting_started"}:
        return (
            f"Tout programme Dart commence dans `main`. "
            f"Cet exemple sur « {title} » montre le squelette minimal : "
            "déclarer des données, faire un calcul ou une action, afficher le résultat."
        )

    if focus == "flutter_intro":
        return (
            "Flutter construit l’interface comme un arbre de widgets. "
            "Même sans émulateur ici, tu dois savoir dire ce que chaque widget apporte à l’écran."
        )

    if focus == "dart_vs_flutter":
        return (
            "Dart est le langage ; Flutter est le kit UI qui s’appuie sur Dart. "
            "L’exemple ci-dessous reste du Dart exécutable : c’est la base avant les widgets."
        )

    if variant_index > 1:
        return (
            f"Variante pour solidifier « {title} ». "
            "Lis le code, prédits le résultat, puis compare avec la sortie. "
            "L’intérêt : voir ce qui change quand les valeurs changent."
        )

    templates = {
        "function": (
            f"Tu dois refaire le même calcul plusieurs fois. "
            f"Sans fonction, tu recopies les lignes — et tu oublies une copie au moindre changement. "
            f"« {title} » montre comment écrire la logique une fois, puis l’appeler avec d’autres valeurs."
        ),
        "class": (
            f"Tu représentes plusieurs entités du même type. "
            f"« {title} » te donne un modèle : la classe décrit la structure, chaque objet est une instance."
        ),
        "list": (
            f"Plusieurs valeurs ordonnées (notes, noms…) : une variable par élément devient ingérable. "
            f"Avec « {title} », tout est regroupé dans une collection ordonnée."
        ),
        "set": (
            f"Tu veux une collection sans doublons. "
            f"C’est le rôle de « {title} » — regarde ce qui se passe si la même valeur revient."
        ),
        "map": (
            f"Tu associes une clé à une valeur (nom → âge…). "
            f"« {title} » stocke ces paires ; tu les lis ensuite par clé."
        ),
        "condition": (
            f"Le programme doit choisir une branche. "
            f"Avec « {title} », tu testes une condition et tu n’exécutes que le bon bloc. "
            "Prédits le chemin avant de lire le résultat."
        ),
        "loop": (
            f"Tu répètes une action. "
            f"« {title} » évite de recopier le même code : compte les tours, puis vérifie."
        ),
        "async": (
            f"Certaines opérations prennent du temps. "
            f"Avec « {title} », `await` fixe la chronologie : tu attends la valeur avant de continuer."
        ),
        "flutter_ui": (
            f"L’UI Flutter est un arbre de widgets. "
            f"« {title} » montre parent, enfants et propriétés — explique ce que construit chaque ligne."
        ),
        "flutter_state": (
            f"L’écran réagit quand une donnée change. "
            f"« {title} » relie l’état à la reconstruction de l’UI."
        ),
        "general": (
            f"Exemple concret pour « {title} ». "
            "Repère les données, le traitement, puis ce qui s’affiche — "
            "ensuite on décortique pièce par pièce."
        ),
    }
    return templates.get(kind, templates["general"])


def _retain(title: str, kind: str, code: str, variant_index: int) -> str:
    focus = _title_focus(title)
    if focus == "what_is_programming":
        return (
            "Programmer = entrée → étapes déterministes → sortie observable. "
            "Si tu ne peux pas expliquer ces trois parties, tu n’as pas encore compris l’exemple."
        )
    if focus == "what_is_language":
        if variant_index > 1:
            return (
                "Une seule erreur de forme (`;` manquant, mauvais mot-clé) suffit à bloquer l’exécution. "
                "À l’oral : montre que tu sais repérer la faute, pas seulement lire la sortie."
            )
        return (
            "Retiens la forme minimale d’un fichier Dart : commentaire optionnel, `main`, instructions terminées. "
            "Le résultat console vient après la syntaxe correcte — jamais l’inverse."
        )
    if focus in {"dart_intro", "program_structure", "getting_started"}:
        return (
            "Retiens : tout démarre dans `main`, puis viennent déclarations et instructions. "
            "Sans exécution, tu ne valides jamais ta logique."
        )
    if focus == "dart_vs_flutter":
        return "Dart = langage. Flutter = framework UI par-dessus Dart. Ne les confonds pas à l’oral."
    if focus == "flutter_intro":
        return "En Flutter, explique toujours l’arbre : quel parent, quels enfants, quelles propriétés."

    if variant_index > 1:
        return (
            f"Si tu changes une valeur dans cet exemple de « {title} », "
            "tu dois pouvoir prédire le nouveau résultat avant de l’exécuter."
        )

    mapping = {
        "function": (
            f"Une fonction liée à « {title} » reçoit des arguments, traite, "
            "et peut renvoyer un résultat avec `return`."
        ),
        "class": (
            f"Pour « {title} » : la classe est le modèle, l’objet est l’instance. "
            "Le constructeur initialise les champs à la création."
        ),
        "list": (
            "Dans une List, le premier élément a l’indice 0. "
            f"Retiens `add`, `length` et le parcours pour « {title} »."
        ),
        "set": (
            "Un Set ignore les doublons. "
            f"Utile pour « {title} » dès que l’unicité compte."
        ),
        "map": (
            "Une Map associe clé → valeur. "
            f"Pour « {title} », tu accèdes avec `map[clé]`."
        ),
        "condition": (
            f"Avec « {title} », seule la branche vraie s’exécute. "
            "Prédits toujours le chemin avant d’expliquer."
        ),
        "loop": (
            f"Pour « {title} » : départ, condition d’arrêt, mise à jour, "
            "et rôle du corps à chaque tour."
        ),
        "async": (
            f"Dans « {title} », `await` attend la fin d’un Future. "
            "Sans lui, tu manipules une promesse, pas la valeur."
        ),
        "flutter_ui": (
            f"Pour « {title} », explique l’arbre : parent, enfants, propriétés."
        ),
        "flutter_state": (
            f"Pour « {title} », `setState` signale un changement et demande le rebuild."
        ),
        "general": (
            f"Explique « {title} » en trois temps : données → traitement → résultat observé."
        ),
    }
    text = mapping.get(kind, mapping["general"])
    m = re.search(
        r"^\s*(?:void|int|double|String|bool|[A-Z]\w*)\s+(\w+)\s*\(",
        code,
        flags=re.M,
    )
    if m and kind == "function" and m.group(1) != "main":
        text = (
            f"La fonction `{m.group(1)}` illustre « {title} » : "
            "paramètres en entrée, logique au milieu, résultat en sortie."
        )
    m = re.search(r"\bclass\s+(\w+)", code)
    if m and kind == "class":
        text = (
            f"La classe `{m.group(1)}` est le modèle ; "
            f"`{m.group(1)}(...)` crée un objet — cœur de « {title} »."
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

    for m in re.finditer(r"import\s+['\"]([^'\"]+)['\"]", code):
        add(f"import '{m.group(1)}'", "Importe la bibliothèque nécessaire avant d’utiliser ses symboles.")

    m = re.search(r"class\s+(\w+)(?:\s+extends\s+(\w+))?", code)
    if m:
        if m.group(2):
            add(
                f"class {m.group(1)} extends {m.group(2)}",
                f"Déclare la classe `{m.group(1)}` qui hérite de `{m.group(2)}`.",
            )
        else:
            add(f"class {m.group(1)}", f"Déclare le modèle `{m.group(1)}` : structure + comportements.")

    # Commentaires utiles (souvent pédagogiques dans les intros)
    for m in re.finditer(r"//\s*(.+)", code):
        note = m.group(1).strip()
        if note and len(note) > 8:
            add(f"// {note[:60]}", "Commentaire pour le lecteur : n’est pas exécuté.")
            break

    for m in re.finditer(
        r"^\s*(String|int|double|bool|List<[^>]+>|Map<[^>]+>|Set<[^>]+>|[A-Z]\w*\??)\s+(\w+)\s*;",
        code,
        flags=re.M,
    ):
        add(f"{m.group(1)} {m.group(2)}", f"Champ `{m.group(2)}` de type `{m.group(1)}`.")

    m = re.search(r"([A-Z]\w*)\s*\(([^)]*this\.[^)]*)\)", code)
    if m:
        add(
            f"{m.group(1)}({m.group(2).strip()})",
            "Constructeur : initialise les champs à la création de l’objet.",
        )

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

    # Déclarations locales int/final/const
    for m in re.finditer(
        r"^\s*(?:const|final|var|int|double|String|bool|num)\s+(\w+)\s*=\s*([^;]+);",
        code,
        flags=re.M,
    ):
        name, value = m.group(1), m.group(2).strip()
        if re.search(r"[+\-*/]", value) and not re.fullmatch(r"-?\d+(?:\.\d+)?", value):
            add(
                f"{name} = {value}",
                f"Traitement : calcule `{value}` et stocke le résultat dans `{name}`.",
            )
        else:
            add(
                f"{name} = {value}",
                f"Donnée d’entrée `{name}` : part de la valeur `{value}`.",
            )

    m = re.search(r"(\w+)\s*\([^)]*\)\s*=>\s*([^;]+);", code)
    if m and m.group(1) != "builder":
        add(
            f"{m.group(1)}(...) => ...",
            f"Forme fléchée : calcule directement `{m.group(2).strip()}`.",
        )

    m = re.search(r"return\s+([^;]+);", code)
    if m:
        add(f"return {m.group(1).strip()}", "Renvoie ce résultat à l’appelant et termine la fonction.")

    if "required " in code:
        add("required ...", "Paramètre nommé obligatoire : tu dois le fournir à l’appel.")
    if ".add(" in code:
        add(".add(...)", "Ajoute un élément à la collection.")
    if ".remove(" in code:
        add(".remove(...)", "Retire un élément de la collection.")
    if ".length" in code:
        add(".length", "Nombre d’éléments dans la collection.")
    if "for (" in code or "for(" in code:
        add("for (...)", "Boucle : répète le corps tant que la condition d’arrêt n’est pas atteinte.")
    if re.search(r"\bif\s*\(", code):
        add("if (...)", "Test : le bloc suivant ne s’exécute que si la condition est vraie.")
    if "else" in code:
        add("else", "Branche alternative : seulement si le `if` était faux.")
    if "print(" in code:
        add("print(...)", "Affiche une valeur dans la console — c’est la sortie observable.")
    if "runApp(" in code:
        add("runApp(...)", "Démarre l’application Flutter avec le widget racine.")
    if "setState(" in code:
        add("setState(() { ... })", "Signale un changement d’état et demande le rebuild de l’UI.")
    if "Navigator.push" in code:
        add("Navigator.push(...)", "Empile un nouvel écran sur la pile de navigation.")

    if len(rows) < 3 and walkthrough:
        for step in walkthrough[:8]:
            if isinstance(step, dict) and step.get("line") and step.get("explanation"):
                add(str(step["line"])[:80], str(step["explanation"]))

    if len(rows) < 2:
        for raw in code.splitlines():
            s = raw.strip()
            if not s or s in {"{", "}"} or s.startswith("//"):
                continue
            add(s[:80], "Étape importante : explique son rôle en une phrase.")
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
    # Préférer une sortie résolue ; ignorer les sorties brutes du type "$var ..."
    result = expected_output
    if result and ("$" in result or "interpolation" in result.lower()):
        result = _guess_result(code) or result
    if not result:
        result = _guess_result(code)
    # Nettoie le préfixe legacy "Console : "
    if result and result.startswith("Console : "):
        cleaned = result[len("Console : ") :]
        if " · " in cleaned and "$" not in cleaned:
            # Ancien format multi-print ambigu → recalcule
            result = _guess_result(code) or cleaned.split(" · ")[0]
        else:
            result = cleaned

    scenario = _scenario(title, code, kind, variant_index)
    does = what_code_does(
        title, code, commentary=commentary, variant_index=variant_index
    )
    reason = why_this_example(title, code, why=why, variant_index=variant_index)

    blocks: list[dict[str, Any]] = [
        {"type": "prose", "text": scenario},
        {
            "type": "code",
            "title": example_title or (f"Exemple {variant_index}"),
            "code": code,
            "result": result,
        },
        {
            "type": "callout",
            "variant": "tip",
            "title": "Ce que fait ce code",
            "text": does,
        },
        {
            "type": "callout",
            "variant": "tip",
            "title": "Pourquoi cet exemple",
            "text": reason,
        },
    ]

    rows = _decomposition_rows(code, walkthrough)
    blocks.append(
        {
            "type": "prose",
            "text": "Décortiquons les pièces utiles de cet exemple :",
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

    blocks.append(
        {
            "type": "callout",
            "variant": "remember",
            "title": "À retenir",
            "text": _retain(title, kind, code, variant_index),
        }
    )

    return blocks
