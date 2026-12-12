DART_TEMPLATES = [
    {
        "id": "hello",
        "title": "Hello Dart",
        "description": "Premier programme console",
        "topic": "Introduction",
        "source": """void main() {
  final name = 'Flutter Learning Studio';
  print('Hello from $name');
}
""",
    },
    {
        "id": "variables",
        "title": "Variables et types",
        "description": "String, int, bool, interpolation",
        "topic": "Variables",
        "source": """void main() {
  String student = 'Awa';
  int score = 16;
  bool admitted = score >= 10;

  print('$student : $score/20');
  print('Admis ? $admitted');
}
""",
    },
    {
        "id": "final-const",
        "title": "final et const",
        "description": "Différence pratique",
        "topic": "Variables",
        "source": """void main() {
  final now = DateTime.now();
  const maxScore = 20;

  print('Heure: $now');
  print('Barème: $maxScore');

  // Essayez de décommenter pour voir l'erreur:
  // maxScore = 25;
}
""",
    },
    {
        "id": "conditions",
        "title": "Conditions if/else",
        "description": "Décision selon une note",
        "topic": "Conditions",
        "source": """void main() {
  final score = 14;

  if (score >= 16) {
    print('Très bien');
  } else if (score >= 10) {
    print('Admis');
  } else {
    print('À retravailler');
  }
}
""",
    },
    {
        "id": "loops",
        "title": "Boucle for",
        "description": "Table de multiplication",
        "topic": "Boucles",
        "source": """void main() {
  const n = 3;
  for (var i = 1; i <= 10; i++) {
    print('$n x $i = ${n * i}');
  }
}
""",
    },
    {
        "id": "functions",
        "title": "Fonctions",
        "description": "Paramètres et valeur de retour",
        "topic": "Fonctions",
        "source": """int add(int a, int b) {
  return a + b;
}

bool isEven(int value) => value % 2 == 0;

void main() {
  print(add(4, 7));
  print(isEven(10));
}
""",
    },
    {
        "id": "list",
        "title": "List",
        "description": "Parcourir et filtrer une liste",
        "topic": "Collections",
        "source": """void main() {
  final scores = <int>[8, 12, 15, 9, 18];
  final passed = scores.where((s) => s >= 10).toList();

  print('Notes: $scores');
  print('Admis: $passed');
  print('Moyenne: ${scores.reduce((a, b) => a + b) / scores.length}');
}
""",
    },
    {
        "id": "class",
        "title": "Classe et objet",
        "description": "POO de base",
        "topic": "POO",
        "source": """class Student {
  String name;
  int age;

  Student(this.name, this.age);

  void introduce() {
    print('Je suis $name, $age ans');
  }
}

void main() {
  final s = Student('Awa', 20);
  s.introduce();
}
""",
    },
    {
        "id": "null-safety",
        "title": "Null safety",
        "description": "?. et ??",
        "topic": "Null safety",
        "source": """void main() {
  String? nickname;
  print(nickname ?? 'Sans pseudo');
  print(nickname?.toUpperCase());

  nickname = 'FlutterDev';
  print(nickname ?? 'Sans pseudo');
  print(nickname?.toUpperCase());
}
""",
    },
    {
        "id": "async",
        "title": "async / await",
        "description": "Future simple",
        "topic": "Asynchrone",
        "source": """Future<String> loadTitle() async {
  await Future.delayed(const Duration(milliseconds: 200));
  return 'Données prêtes';
}

Future<void> main() async {
  print('Chargement...');
  final title = await loadTitle();
  print(title);
}
""",
    },
]
