"""
Données d'évaluation pour la préparation à l'examen Flutter.
Clé exercice/quiz: (module_order, lesson_title)
"""

from courses.exams_bank import EXAMS
from courses.quiz_bank import EXTRA_QUIZZES

EXERCISES = [
    {
        "module_order": 2,
        "lesson_title": "Déclaration des variables",
        "title": "Fiche étudiant",
        "statement": "Crée trois variables (nom, age, isStudent) puis affiche une phrase complète.",
        "objective": "Savoir déclarer et utiliser des variables typées.",
        "instructions": "Utilise String, int et bool. Affiche avec print et interpolation.",
        "example": "Awa a 20 ans (étudiant: true)",
        "constraints": "Doit contenir main() et au moins un print.",
        "starter_code": """void main() {
  // TODO: déclare name, age, isStudent
  // TODO: affiche une phrase
}
""",
        "difficulty": "beginner",
        "exercise_type": "write_function",
        "expected_behavior": "Affiche une phrase contenant le nom et l'âge.",
        "correction": """void main() {
  String name = 'Awa';
  int age = 20;
  bool isStudent = true;
  print('$name a $age ans (étudiant: $isStudent)');
}
""",
        "test_cases": [
            {"id": "has_main", "type": "contains", "value": "void main(", "label": "Contient main()"},
            {"id": "has_string", "type": "contains_any", "value": ["String ", "var "], "label": "Déclare une variable texte"},
            {"id": "has_print", "type": "contains", "value": "print(", "label": "Affiche un résultat"},
        ],
        "hints": ["Commence par déclarer les 3 variables.", "Utilise l'interpolation: '$name'"],
        "is_guided": True,
        "order": 1,
    },
    {
        "module_order": 2,
        "lesson_title": "final et const",
        "title": "Choisir final ou const",
        "statement": "Déclare une constante maxScore = 20 et une final createdAt = DateTime.now(), puis affiche-les.",
        "objective": "Distinguer final et const.",
        "instructions": "N'utilise pas const avec DateTime.now().",
        "example": "maxScore et createdAt affichés",
        "constraints": "Doit utiliser final et const correctement.",
        "starter_code": """void main() {
  // TODO
}
""",
        "difficulty": "beginner",
        "exercise_type": "complete",
        "expected_behavior": "Compile et affiche les deux valeurs.",
        "correction": """void main() {
  const maxScore = 20;
  final createdAt = DateTime.now();
  print(maxScore);
  print(createdAt);
}
""",
        "test_cases": [
            {"id": "has_const", "type": "contains", "value": "const ", "label": "Utilise const"},
            {"id": "has_final", "type": "contains", "value": "final ", "label": "Utilise final"},
            {"id": "no_bad_const_now", "type": "not_contains", "value": "const DateTime.now", "label": "N'utilise pas const DateTime.now()"},
            {"id": "has_print", "type": "contains", "value": "print(", "label": "Affiche un résultat"},
        ],
        "hints": ["const = connu à la compilation", "DateTime.now() => final"],
        "is_guided": True,
        "order": 1,
    },
    {
        "module_order": 3,
        "lesson_title": "if",
        "title": "Admission selon la note",
        "statement": "Selon score, affiche 'Admis' si >= 10, sinon 'Ajourné'.",
        "objective": "Maîtriser if/else.",
        "instructions": "Utilise une variable score puis une condition.",
        "example": "score = 12 => Admis",
        "constraints": "Doit contenir if et else.",
        "starter_code": """void main() {
  int score = 12;
  // TODO
}
""",
        "difficulty": "beginner",
        "exercise_type": "complete",
        "expected_behavior": "Affiche Admis ou Ajourné.",
        "correction": """void main() {
  int score = 12;
  if (score >= 10) {
    print('Admis');
  } else {
    print('Ajourné');
  }
}
""",
        "test_cases": [
            {"id": "has_if", "type": "contains", "value": "if (", "label": "Contient if"},
            {"id": "has_else", "type": "contains", "value": "else", "label": "Contient else"},
            {"id": "compares", "type": "contains_any", "value": [">=", ">"], "label": "Compare la note"},
            {"id": "prints", "type": "contains", "value": "print(", "label": "Affiche le résultat"},
        ],
        "hints": ["Écris if (score >= 10) { ... } else { ... }"],
        "is_guided": False,
        "order": 1,
    },
    {
        "module_order": 4,
        "lesson_title": "Déclaration d'une fonction",
        "title": "Fonction multiply",
        "statement": "Écris une fonction multiply(a, b) qui renvoie le produit, puis teste-la dans main.",
        "objective": "Déclarer une fonction avec retour.",
        "instructions": "Signature conseillée: int multiply(int a, int b)",
        "example": "multiply(3, 4) => 12",
        "constraints": "La fonction doit utiliser return ou =>.",
        "starter_code": """// TODO: écrire multiply

void main() {
  // TODO: tester multiply
}
""",
        "difficulty": "beginner",
        "exercise_type": "write_function",
        "expected_behavior": "Affiche le produit.",
        "correction": """int multiply(int a, int b) {
  return a * b;
}

void main() {
  print(multiply(3, 4));
}
""",
        "test_cases": [
            {"id": "has_fn", "type": "contains", "value": "multiply", "label": "Déclare multiply"},
            {"id": "has_return", "type": "contains_any", "value": ["return ", "=>"], "label": "Renvoie une valeur"},
            {"id": "calls_fn", "type": "contains", "value": "multiply(", "label": "Appelle la fonction"},
        ],
        "hints": ["Pense à return a * b;"],
        "is_guided": True,
        "order": 1,
    },
    {
        "module_order": 5,
        "lesson_title": "List",
        "title": "Filtrer les notes admises",
        "statement": "À partir d'une List<int> de notes, affiche seulement celles >= 10.",
        "objective": "Manipuler une List.",
        "instructions": "Tu peux utiliser where ou une boucle for.",
        "example": "[8, 12, 15, 9] => 12 et 15",
        "constraints": "Doit contenir une liste et un parcours/filtre.",
        "starter_code": """void main() {
  final scores = <int>[8, 12, 15, 9];
  // TODO
}
""",
        "difficulty": "intermediate",
        "exercise_type": "collection",
        "expected_behavior": "Affiche les notes >= 10.",
        "correction": """void main() {
  final scores = <int>[8, 12, 15, 9];
  for (final score in scores) {
    if (score >= 10) {
      print(score);
    }
  }
}
""",
        "test_cases": [
            {"id": "has_list", "type": "contains_any", "value": ["[", "List"], "label": "Utilise une liste"},
            {"id": "filters", "type": "contains_any", "value": [">=", "where("], "label": "Filtre les notes"},
            {"id": "prints", "type": "contains", "value": "print(", "label": "Affiche les résultats"},
        ],
        "hints": ["for (final score in scores) { if (score >= 10) print(score); }"],
        "is_guided": False,
        "order": 1,
    },
    {
        "module_order": 6,
        "lesson_title": "Classes et objets",
        "title": "Classe Product",
        "statement": "Crée une classe Product(name, price) avec une méthode display(), puis instancie un produit.",
        "objective": "Créer une classe et un objet.",
        "instructions": "Utilise un constructeur et une méthode.",
        "example": "Product('Stylo', 200)",
        "constraints": "Doit contenir class et une méthode.",
        "starter_code": """// TODO: class Product

void main() {
  // TODO: créer un produit et appeler display()
}
""",
        "difficulty": "intermediate",
        "exercise_type": "write_class",
        "expected_behavior": "Affiche les infos du produit.",
        "correction": """class Product {
  String name;
  double price;
  Product(this.name, this.price);
  void display() {
    print('$name : $price');
  }
}

void main() {
  final p = Product('Stylo', 200);
  p.display();
}
""",
        "test_cases": [
            {"id": "has_class", "type": "contains", "value": "class ", "label": "Déclare une classe"},
            {"id": "has_method", "type": "contains", "value": "display", "label": "Possède display()"},
            {"id": "instanciates", "type": "contains", "value": "Product(", "label": "Crée une instance"},
        ],
        "hints": ["class Product { ... } puis Product(this.name, this.price);"],
        "is_guided": True,
        "order": 1,
    },
    {
        "module_order": 12,
        "lesson_title": "setState()",
        "title": "Expliquer setState",
        "statement": "Dans un commentaire ou un print, explique en une phrase à quoi sert setState, puis écris un exemple minimal de setState(() { count++; }).",
        "objective": "Comprendre le lien état/UI.",
        "instructions": "Pas besoin d'une app Flutter complète: montre juste l'appel setState.",
        "example": "setState(() { count++; });",
        "constraints": "Doit mentionner setState.",
        "starter_code": """void main() {
  // TODO: explique setState
  // TODO: montre un appel setState
}
""",
        "difficulty": "exam",
        "exercise_type": "analyze",
        "expected_behavior": "Contient une explication et un setState.",
        "correction": """void main() {
  print('setState demande à Flutter de reconstruire l UI après un changement d état');
  // setState(() { count++; });
}
""",
        "test_cases": [
            {"id": "mentions", "type": "contains", "value": "setState", "label": "Mentionne setState"},
            {"id": "explains", "type": "contains_any", "value": ["rebuild", "reconstr", "UI", "état", "etat"], "label": "Explique le rôle"},
        ],
        "hints": ["setState = signal de rebuild de l'UI"],
        "is_guided": False,
        "order": 1,
    },
    {
        "module_order": 3,
        "lesson_title": "Boucle for",
        "title": "Somme 1 à n",
        "statement": "Calcule et affiche la somme des entiers de 1 à 10 avec une boucle for.",
        "objective": "Maîtriser for et l'accumulation.",
        "instructions": "Utilise une variable sum initialisée à 0.",
        "example": "1+...+10 = 55",
        "constraints": "Doit contenir for et print.",
        "starter_code": "void main() {\n  // TODO: somme 1..10\n}\n",
        "difficulty": "beginner",
        "exercise_type": "complete",
        "expected_behavior": "Affiche 55.",
        "correction": "void main() {\n  var sum = 0;\n  for (var i = 1; i <= 10; i++) {\n    sum += i;\n  }\n  print(sum);\n}\n",
        "test_cases": [
            {"id": "has_for", "type": "contains", "value": "for (", "label": "Utilise for"},
            {"id": "has_print", "type": "contains", "value": "print(", "label": "Affiche le résultat"},
        ],
        "hints": ["for (var i = 1; i <= 10; i++) sum += i;"],
        "is_guided": True,
        "order": 1,
    },
    {
        "module_order": 7,
        "lesson_title": "Null safety",
        "title": "Repli avec ??",
        "statement": "Déclare String? city; puis affiche city ?? 'Inconnue'.",
        "objective": "Utiliser l'opérateur ??",
        "instructions": "Ne force pas avec !.",
        "example": "Inconnue",
        "constraints": "Doit utiliser ??",
        "starter_code": "void main() {\n  String? city;\n  // TODO\n}\n",
        "difficulty": "beginner",
        "exercise_type": "complete",
        "expected_behavior": "Affiche Inconnue.",
        "correction": "void main() {\n  String? city;\n  print(city ?? 'Inconnue');\n}\n",
        "test_cases": [
            {"id": "has_qq", "type": "contains", "value": "??", "label": "Utilise ??"},
            {"id": "has_print", "type": "contains", "value": "print(", "label": "Affiche"},
            {"id": "no_bang", "type": "not_contains", "value": "city!", "label": "N'utilise pas city!"},
        ],
        "hints": ["print(city ?? 'Inconnue');"],
        "is_guided": True,
        "order": 1,
    },
    {
        "module_order": 9,
        "lesson_title": "Row",
        "title": "Composer Row Icon + Text",
        "statement": "Écris un snippet Dart/Flutter montrant une Row avec Icon et Text (même sans runApp complet).",
        "objective": "Retenir Row children.",
        "instructions": "Montre Row(children: [...]).",
        "example": "Row(children: [Icon(...), Text('Favori')])",
        "constraints": "Doit contenir Row et children.",
        "starter_code": "// TODO: Row avec Icon + Text\n",
        "difficulty": "beginner",
        "exercise_type": "complete",
        "expected_behavior": "Contient Row et children.",
        "correction": "Row(children: [Icon(Icons.star), Text('Favori')])\n",
        "test_cases": [
            {"id": "has_row", "type": "contains", "value": "Row(", "label": "Utilise Row"},
            {"id": "has_children", "type": "contains", "value": "children:", "label": "Déclare children"},
        ],
        "hints": ["Row(children: [ ... ])"],
        "is_guided": True,
        "order": 1,
    },
    {
        "module_order": 11,
        "lesson_title": "Navigator.push",
        "title": "Écrire un Navigator.push",
        "statement": "Écris un appel Navigator.push avec MaterialPageRoute (snippet).",
        "objective": "Mémoriser la navigation push.",
        "instructions": "Pas besoin d'une app complète.",
        "example": "Navigator.push(context, MaterialPageRoute(builder: (_) => Page()));",
        "constraints": "Doit contenir Navigator.push et MaterialPageRoute.",
        "starter_code": "// TODO: Navigator.push(...)\n",
        "difficulty": "intermediate",
        "exercise_type": "complete",
        "expected_behavior": "Snippet de navigation.",
        "correction": "Navigator.push(\n  context,\n  MaterialPageRoute(builder: (context) => const DetailPage()),\n);\n",
        "test_cases": [
            {"id": "has_push", "type": "contains", "value": "Navigator.push", "label": "Utilise push"},
            {"id": "has_route", "type": "contains", "value": "MaterialPageRoute", "label": "Utilise MaterialPageRoute"},
        ],
        "hints": ["MaterialPageRoute(builder: (context) => ...)"],
        "is_guided": False,
        "order": 1,
    },
    {
        "module_order": 13,
        "lesson_title": "FutureBuilder",
        "title": "États FutureBuilder",
        "statement": "Dans un commentaire ou print, liste les 3 états UI loading/data/error, puis montre un if snapshot.hasError.",
        "objective": "Retenir les états async UI.",
        "instructions": "Snippet conceptuel accepté.",
        "example": "waiting / data / error",
        "constraints": "Mentionner waiting ou loading, hasError, data.",
        "starter_code": "void main() {\n  // TODO: 3 états + hasError\n}\n",
        "difficulty": "intermediate",
        "exercise_type": "analyze",
        "expected_behavior": "Mentionne les états.",
        "correction": "void main() {\n  print('loading / data / error');\n  // if (snapshot.hasError) ...\n  // else if (snapshot.hasData) ...\n}\n",
        "test_cases": [
            {"id": "mentions_error", "type": "contains_any", "value": ["hasError", "error"], "label": "Mentionne error"},
            {"id": "mentions_load", "type": "contains_any", "value": ["loading", "waiting", "ConnectionState"], "label": "Mentionne loading/waiting"},
        ],
        "hints": ["loading, data, error"],
        "is_guided": True,
        "order": 1,
    },
]
