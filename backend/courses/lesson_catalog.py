"""
Catalogue pédagogique Flutter Learning Studio.

Les leçons prioritaires pour l'examen ont un contenu rédigé à la main.
Les autres leçons sont enrichies via knowledge_base (dart.dev / docs.flutter.dev),
avec un fallback structuré si le titre n'est pas encore indexé.
"""

from __future__ import annotations

import re

from courses.knowledge_base import lookup as kb_lookup
from courses.narrative_builder import build_narrative


def lesson(
    *,
    introduction: str,
    analogy: str,
    definitions: list[dict],
    explanation: str,
    examples: list[dict],
    line_by_line: list[dict],
    common_errors: list[str],
    best_practices: list[str],
    summary: list[str],
    guided_exercise: dict,
    autonomous_exercise: dict,
    checkpoint_question: str,
    exam_tips: list[str] | None = None,
) -> dict:
    return {
        "introduction": introduction,
        "analogy": analogy,
        "definitions": definitions,
        "explanation": explanation,
        "examples": examples,
        "line_by_line": line_by_line,
        "common_errors": common_errors,
        "best_practices": best_practices,
        "summary": summary,
        "guided_exercise": guided_exercise,
        "autonomous_exercise": autonomous_exercise,
        "checkpoint_question": checkpoint_question,
        "exam_tips": exam_tips or [],
    }


PRIORITY_CONTENT: dict[tuple[int, str], dict] = {
    (1, "Présentation de Dart"): lesson(
        introduction=(
            "Dart est le langage de programmation utilisé pour écrire des applications Flutter. "
            "Avant de construire des interfaces, tu dois comprendre comment Dart déclare des variables, "
            "exécute des instructions et organise le code."
        ),
        analogy=(
            "Si Flutter est le chantier qui assemble l'application, Dart est la langue parlée par les ouvriers. "
            "Sans Dart, Flutter ne peut rien construire."
        ),
        definitions=[
            {
                "term": "Dart",
                "definition": "Langage orienté objet, typé, optimisé pour UI et applications multiplateformes.",
            },
            {
                "term": "main()",
                "definition": "Point d'entrée d'un programme Dart. L'exécution commence ici.",
            },
        ],
        explanation=(
            "Dart ressemble à Java, JavaScript ou C# sur certains points, mais avec une syntaxe claire "
            "et un système de types fort. En Flutter, presque tout ce que tu écris (widgets, logique, états) "
            "est du Dart. Pour l'examen, retiens : Dart = langage, Flutter = framework UI."
        ),
        examples=[
            {
                "title": "Premier programme Dart",
                "code": "void main() {\n  print('Bonjour Dart');\n}\n",
                "commentary": "Le programme démarre dans main() et affiche un texte dans la console.",
            }
        ],
        line_by_line=[
            {"line": "void main() {", "explanation": "Déclare la fonction principale sans valeur de retour."},
            {"line": "print('Bonjour Dart');", "explanation": "Affiche une chaîne de caractères."},
            {"line": "}", "explanation": "Ferme le bloc de la fonction."},
        ],
        common_errors=[
            "Confondre Dart et Flutter.",
            "Oublier main() comme point d'entrée.",
            "Oublier le point-virgule à la fin d'une instruction.",
        ],
        best_practices=[
            "Toujours commencer par un exemple minimal exécutable.",
            "Lire chaque ligne avant de recopier.",
            "Tester immédiatement dans le Code Lab.",
        ],
        summary=[
            "Dart est le langage de Flutter.",
            "main() est le point d'entrée.",
            "print() affiche dans la console.",
        ],
        guided_exercise={
            "title": "Exercice guidé",
            "statement": "Modifie le message affiché par print() et explique ce qui change.",
        },
        autonomous_exercise={
            "title": "Exercice autonome",
            "statement": "Écris un programme qui affiche ton prénom puis 'Je prépare Flutter'.",
        },
        checkpoint_question="Quelle est la différence entre Dart et Flutter ?",
        exam_tips=["On te demandera souvent de distinguer langage et framework."],
    ),
    (2, "Déclaration des variables"): lesson(
        introduction=(
            "Une variable est une boîte nommée qui stocke une valeur. En Dart, tu choisis un type "
            "(explicite ou inféré) et tu peux ensuite lire ou modifier cette valeur selon les règles."
        ),
        analogy=(
            "Imagine une étiquette collée sur une boîte : 'age'. Dedans, tu places 20. "
            "Plus tard, tu peux ouvrir la boîte pour lire 20, ou remplacer par 21."
        ),
        definitions=[
            {"term": "Variable", "definition": "Emplacement nommé qui contient une valeur."},
            {"term": "Type", "definition": "Nature de la valeur : int, String, bool, etc."},
            {"term": "Inférence", "definition": "Dart déduit le type grâce à var si la valeur est claire."},
        ],
        explanation=(
            "En Dart, tu peux écrire `int age = 20;` ou `var age = 20;`. Dans les deux cas, age est un entier. "
            "Le type évite beaucoup d'erreurs : tu ne peux pas mettre un texte dans un int. "
            "Pour l'examen, sache déclarer, initialiser, et expliquer le type d'une variable."
        ),
        examples=[
            {
                "title": "Déclarations typées",
                "code": (
                    "void main() {\n"
                    "  String name = 'Awa';\n"
                    "  int age = 20;\n"
                    "  bool isStudent = true;\n"
                    "  print('$name a $age ans');\n"
                    "}\n"
                ),
                "commentary": "Chaque variable a un type clair. L'interpolation affiche leurs valeurs.",
            },
            {
                "title": "Avec var",
                "code": "void main() {\n  var city = 'Bamako';\n  print(city);\n}\n",
                "commentary": "Dart infère que city est une String.",
            },
        ],
        line_by_line=[
            {"line": "String name = 'Awa';", "explanation": "Crée une variable texte initialisée."},
            {"line": "int age = 20;", "explanation": "Stocke un entier."},
            {"line": "print('$name a $age ans');", "explanation": "Insère les valeurs dans une phrase."},
        ],
        common_errors=[
            "Utiliser une variable avant de l'initialiser.",
            "Mélanger les types (mettre un int dans une String sans conversion).",
            "Oublier les guillemets autour d'un texte.",
        ],
        best_practices=[
            "Choisis des noms explicites : age, total, isReady.",
            "Préfère un type explicite quand cela aide la lecture.",
            "Initialise dès que possible.",
        ],
        summary=[
            "Une variable a un nom, un type et une valeur.",
            "int, String, bool sont des types de base.",
            "var laisse Dart déduire le type.",
        ],
        guided_exercise={
            "title": "Exercice guidé",
            "statement": "Déclare productName (String), price (double) et inStock (bool), puis affiche-les.",
        },
        autonomous_exercise={
            "title": "Exercice autonome",
            "statement": "Crée 3 variables pour un étudiant (nom, note, admis) et affiche une phrase complète.",
        },
        checkpoint_question="Que signifie int age = 20; ? Explique chaque mot.",
        exam_tips=["Sois capable d'écrire une déclaration correcte sans modèle sous les yeux."],
    ),
    (2, "final et const"): lesson(
        introduction=(
            "final et const servent à créer des valeurs qui ne changent pas. "
            "La différence fine entre les deux est souvent demandée à l'examen."
        ),
        analogy=(
            "final = tu remplis la boîte une seule fois, éventuellement plus tard. "
            "const = la boîte est remplie dès la compilation, avec une valeur déjà connue."
        ),
        definitions=[
            {"term": "final", "definition": "Assignée une seule fois, valeur connue à l'exécution."},
            {"term": "const", "definition": "Constante de compilation, valeur connue à l'avance."},
        ],
        explanation=(
            "`final now = DateTime.now();` est valide car la valeur est fixée une fois à l'exécution. "
            "`const pi = 3.14;` est valide car 3.14 est connu à la compilation. "
            "`const now = DateTime.now();` est invalide : DateTime.now() n'est pas constant à la compilation."
        ),
        examples=[
            {
                "title": "final vs const",
                "code": (
                    "void main() {\n"
                    "  final name = 'Flutter';\n"
                    "  const maxScore = 20;\n"
                    "  print('$name / $maxScore');\n"
                    "}\n"
                ),
                "commentary": "name ne peut plus être réassigné. maxScore est constant dès la compilation.",
            }
        ],
        line_by_line=[
            {"line": "final name = 'Flutter';", "explanation": "Valeur unique, fixée à l'exécution."},
            {"line": "const maxScore = 20;", "explanation": "Constante de compilation."},
        ],
        common_errors=[
            "Réassigner une variable final.",
            "Mettre DateTime.now() dans const.",
            "Croire que final et const sont strictement identiques.",
        ],
        best_practices=[
            "Utilise const quand la valeur est vraiment fixe et connue.",
            "Utilise final pour les valeurs calculées une seule fois.",
            "Préfère l'immuabilité quand c'est possible.",
        ],
        summary=[
            "final = une seule assignation à l'exécution.",
            "const = constante de compilation.",
            "Les deux empêchent la réaffectation.",
        ],
        guided_exercise={
            "title": "Exercice guidé",
            "statement": "Crée une const appName et une final startTime = DateTime.now(). Explique pourquoi const startTime échouerait.",
        },
        autonomous_exercise={
            "title": "Exercice autonome",
            "statement": "Écris un petit programme avec 2 const et 1 final, puis tente une réaffectation pour observer l'erreur.",
        },
        checkpoint_question="Pourquoi const DateTime.now() est incorrect ?",
        exam_tips=["Question classique : différence final / const avec un exemple."],
    ),
    (3, "if"): lesson(
        introduction=(
            "if permet d'exécuter un bloc seulement si une condition est vraie. "
            "C'est la base de toute logique décisionnelle."
        ),
        analogy="Comme un feu rouge : SI le feu est vert, ALORS tu avances.",
        definitions=[
            {"term": "Condition", "definition": "Expression booléenne (true/false)."},
            {"term": "Branche", "definition": "Bloc de code exécuté selon le résultat de la condition."},
        ],
        explanation=(
            "La forme de base est `if (condition) { ... }`. Tu peux ajouter else et else if. "
            "En examen, on teste souvent ta capacité à lire une condition et prédire le résultat."
        ),
        examples=[
            {
                "title": "Note et mention",
                "code": (
                    "void main() {\n"
                    "  int score = 16;\n"
                    "  if (score >= 10) {\n"
                    "    print('Admis');\n"
                    "  }\n"
                    "}\n"
                ),
                "commentary": "Comme score vaut 16, la condition est vraie et 'Admis' s'affiche.",
            }
        ],
        line_by_line=[
            {"line": "if (score >= 10) {", "explanation": "Teste si score est supérieur ou égal à 10."},
            {"line": "print('Admis');", "explanation": "Exécuté uniquement si la condition est vraie."},
        ],
        common_errors=[
            "Écrire if score >= 10 sans parenthèses.",
            "Utiliser = au lieu de == dans une comparaison.",
            "Oublier les accolades sur plusieurs instructions.",
        ],
        best_practices=[
            "Garde les conditions simples et lisibles.",
            "Nomme clairement les variables booléennes : isAdmitted.",
            "Teste les cas limites (exactement 10, 9, 0).",
        ],
        summary=[
            "if exécute un bloc si la condition est true.",
            "La condition doit être booléenne.",
            "Sinon, le bloc est ignoré.",
        ],
        guided_exercise={
            "title": "Exercice guidé",
            "statement": "Affiche 'Majeur' si age >= 18.",
        },
        autonomous_exercise={
            "title": "Exercice autonome",
            "statement": "Selon une température, affiche 'Froid', 'Doux' ou 'Chaud' avec if/else if/else.",
        },
        checkpoint_question="Que se passe-t-il si la condition d'un if est false ?",
        exam_tips=["Entraîne-toi à prédire la sortie sans exécuter."],
    ),
    (3, "Boucle for"): lesson(
        introduction=(
            "La boucle for répète un bloc un nombre contrôlé de fois. "
            "Elle est idéale pour parcourir des listes ou compter."
        ),
        analogy="Comme compter de 1 à 5 à voix haute : tu démarres, tu continues tant que tu n'as pas fini, tu avances d'un cran.",
        definitions=[
            {"term": "for", "definition": "Boucle avec initialisation, condition et incrément."},
            {"term": "Itération", "definition": "Une exécution du corps de la boucle."},
        ],
        explanation=(
            "`for (var i = 0; i < 5; i++)` signifie : commence à 0, continue tant que i < 5, ajoute 1 à chaque tour. "
            "Tu obtiens 0,1,2,3,4. Avec une List, préfère souvent `for (final item in items)`."
        ),
        examples=[
            {
                "title": "Compter de 1 à 5",
                "code": "void main() {\n  for (var i = 1; i <= 5; i++) {\n    print(i);\n  }\n}\n",
                "commentary": "Cinq itérations, de 1 inclus à 5 inclus.",
            },
            {
                "title": "Parcourir une liste",
                "code": (
                    "void main() {\n"
                    "  final fruits = ['mangue', 'banane', 'orange'];\n"
                    "  for (final fruit in fruits) {\n"
                    "    print(fruit);\n"
                    "  }\n"
                    "}\n"
                ),
                "commentary": "for-in lit chaque élément sans gérer l'index manuellement.",
            },
        ],
        line_by_line=[
            {"line": "for (var i = 1; i <= 5; i++) {", "explanation": "Initialise i, teste, puis incrémente."},
            {"line": "print(i);", "explanation": "Affiche la valeur courante."},
        ],
        common_errors=[
            "Écrire i < 5 quand on voulait 5 inclus (i <= 5).",
            "Oublier l'incrément et créer une boucle infinie.",
            "Modifier la collection pendant qu'on la parcourt sans précaution.",
        ],
        best_practices=[
            "Préfère for-in pour parcourir une collection.",
            "Utilise l'index seulement si tu en as vraiment besoin.",
            "Donne des noms clairs : i, index, fruit.",
        ],
        summary=[
            "for répète un bloc avec contrôle de compteur.",
            "for-in parcourt directement les éléments.",
            "Vérifie toujours la condition d'arrêt.",
        ],
        guided_exercise={
            "title": "Exercice guidé",
            "statement": "Affiche la table de 3 (3x1 à 3x10) avec une boucle for.",
        },
        autonomous_exercise={
            "title": "Exercice autonome",
            "statement": "Parcours une liste de notes et affiche seulement celles >= 10.",
        },
        checkpoint_question="Combien de fois s'exécute for (var i = 0; i < 3; i++) ?",
        exam_tips=["On demande souvent le nombre d'itérations ou la sortie exacte."],
    ),
    (4, "Déclaration d'une fonction"): lesson(
        introduction=(
            "Une fonction regroupe des instructions réutilisables. "
            "Elle peut recevoir des paramètres et renvoyer un résultat."
        ),
        analogy="Une recette de cuisine : tu donnes des ingrédients (paramètres) et tu obtiens un plat (retour).",
        definitions=[
            {"term": "Fonction", "definition": "Bloc nommé réutilisable."},
            {"term": "Paramètre", "definition": "Donnée attendue par la fonction."},
            {"term": "Retour", "definition": "Valeur renvoyée avec return."},
        ],
        explanation=(
            "Syntaxe : `typeRetour nom(paramètres) { ... }`. "
            "Exemple : `int add(int a, int b) => a + b;`. "
            "Les fonctions évitent de dupliquer le code et clarifient l'intention."
        ),
        examples=[
            {
                "title": "Fonction avec retour",
                "code": (
                    "int add(int a, int b) {\n"
                    "  return a + b;\n"
                    "}\n\n"
                    "void main() {\n"
                    "  print(add(2, 3));\n"
                    "}\n"
                ),
                "commentary": "add reçoit 2 et 3, renvoie 5, puis main affiche 5.",
            }
        ],
        line_by_line=[
            {"line": "int add(int a, int b) {", "explanation": "Fonction qui renvoie un int et attend deux int."},
            {"line": "return a + b;", "explanation": "Calcule et renvoie la somme."},
            {"line": "print(add(2, 3));", "explanation": "Appelle la fonction et affiche le résultat."},
        ],
        common_errors=[
            "Oublier return alors qu'un type de retour est annoncé.",
            "Mauvaise signature de paramètres.",
            "Confondre déclaration et appel.",
        ],
        best_practices=[
            "Une fonction = une responsabilité claire.",
            "Choisis un nom d'action : calculateTotal, isValid.",
            "Garde-les courtes et testables.",
        ],
        summary=[
            "Une fonction se déclare, s'appelle, et peut retourner une valeur.",
            "Les paramètres alimentent le calcul.",
            "return sort le résultat.",
        ],
        guided_exercise={
            "title": "Exercice guidé",
            "statement": "Écris multiply(a, b) qui renvoie le produit.",
        },
        autonomous_exercise={
            "title": "Exercice autonome",
            "statement": "Écris isEven(int n) qui renvoie true si n est pair.",
        },
        checkpoint_question="Quelle est la différence entre paramètre et argument ?",
        exam_tips=["Sache lire une signature de fonction et prédire son résultat."],
    ),
    (5, "List"): lesson(
        introduction=(
            "List est une collection ordonnée d'éléments. "
            "Tu peux ajouter, lire, modifier et parcourir ses valeurs."
        ),
        analogy="Une file de cases numérotées : index 0, 1, 2...",
        definitions=[
            {"term": "List", "definition": "Collection ordonnée, accessible par index."},
            {"term": "Index", "definition": "Position d'un élément, commence à 0."},
        ],
        explanation=(
            "`final scores = <int>[12, 15, 9];` crée une liste d'entiers. "
            "`scores[0]` vaut 12. `scores.add(18)` ajoute un élément. "
            "Attention à l'index hors limites."
        ),
        examples=[
            {
                "title": "Créer et parcourir",
                "code": (
                    "void main() {\n"
                    "  final names = ['Awa', 'Ibrahim', 'Fatou'];\n"
                    "  print(names[0]);\n"
                    "  names.add('Moussa');\n"
                    "  for (final name in names) {\n"
                    "    print(name);\n"
                    "  }\n"
                    "}\n"
                ),
                "commentary": "On lit le premier élément, on ajoute un nom, puis on parcourt tout.",
            }
        ],
        line_by_line=[
            {"line": "final names = ['Awa', 'Ibrahim', 'Fatou'];", "explanation": "Liste de 3 String."},
            {"line": "names.add('Moussa');", "explanation": "Ajoute un élément à la fin."},
            {"line": "for (final name in names)", "explanation": "Parcourt chaque élément."},
        ],
        common_errors=[
            "Utiliser l'index 1 comme premier élément.",
            "Accéder à names[3] alors qu'il n'y a que 3 éléments (0..2).",
            "Confondre List et Map.",
        ],
        best_practices=[
            "Type tes listes : List<String>, List<int>.",
            "Vérifie isEmpty / length avant certains accès.",
            "Préfère for-in pour un parcours simple.",
        ],
        summary=[
            "List = collection ordonnée.",
            "Index commence à 0.",
            "add, length, for-in sont essentiels.",
        ],
        guided_exercise={
            "title": "Exercice guidé",
            "statement": "Crée une liste de 4 villes, affiche la 2e, puis ajoute une 5e ville.",
        },
        autonomous_exercise={
            "title": "Exercice autonome",
            "statement": "Calcule la moyenne d'une List<int> de notes.",
        },
        checkpoint_question="Quel est l'index du premier élément d'une List ?",
        exam_tips=["Exercice fréquent : manipuler une liste et prédire son contenu."],
    ),
    (6, "Classes et objets"): lesson(
        introduction=(
            "La POO regroupe données et comportements dans des classes. "
            "Un objet est une instance concrète d'une classe."
        ),
        analogy="La classe est le plan d'une maison. L'objet est la maison construite à partir de ce plan.",
        definitions=[
            {"term": "Classe", "definition": "Modèle qui définit attributs et méthodes."},
            {"term": "Objet", "definition": "Instance créée à partir d'une classe."},
            {"term": "Constructeur", "definition": "Méthode spéciale qui initialise l'objet."},
        ],
        explanation=(
            "Exemple : class Student { String name; int age; Student(this.name, this.age); }. "
            "Puis `final s = Student('Awa', 20);`. "
            "Tu manipules s.name, s.age, et éventuellement des méthodes comme s.introduce()."
        ),
        examples=[
            {
                "title": "Classe Student",
                "code": (
                    "class Student {\n"
                    "  String name;\n"
                    "  int age;\n"
                    "  Student(this.name, this.age);\n"
                    "  void introduce() {\n"
                    "    print('Je suis $name, $age ans');\n"
                    "  }\n"
                    "}\n\n"
                    "void main() {\n"
                    "  final s = Student('Awa', 20);\n"
                    "  s.introduce();\n"
                    "}\n"
                ),
                "commentary": "On définit le modèle, on crée une instance, puis on appelle une méthode.",
            }
        ],
        line_by_line=[
            {"line": "class Student {", "explanation": "Déclare le modèle Student."},
            {"line": "Student(this.name, this.age);", "explanation": "Constructeur raccourci Dart."},
            {"line": "final s = Student('Awa', 20);", "explanation": "Crée un objet en mémoire."},
        ],
        common_errors=[
            "Oublier de créer l'objet avant d'utiliser ses membres.",
            "Confondre classe et instance.",
            "Mauvais constructeur (paramètres manquants).",
        ],
        best_practices=[
            "Une classe = un concept clair.",
            "Encapsule les détails internes.",
            "Nomme les classes avec un nom (Student), les méthodes avec un verbe.",
        ],
        summary=[
            "Classe = plan, objet = instance.",
            "Le constructeur initialise.",
            "Les méthodes définissent les comportements.",
        ],
        guided_exercise={
            "title": "Exercice guidé",
            "statement": "Crée une classe Book avec title et pages, puis affiche ses infos.",
        },
        autonomous_exercise={
            "title": "Exercice autonome",
            "statement": "Crée Product(name, price) avec une méthode display().",
        },
        checkpoint_question="Quelle est la différence entre une classe et un objet ?",
        exam_tips=["Question fondamentale de POO, presque toujours présente."],
    ),
    (7, "Null safety"): lesson(
        introduction=(
            "Null safety empêche d'utiliser par erreur une valeur absente (null). "
            "Dart distingue les types non-nullables et nullables."
        ),
        analogy="Une boîte non-nullable doit toujours contenir quelque chose. Une boîte nullable peut être vide.",
        definitions=[
            {"term": "nullable", "definition": "Type qui accepte null, noté String?."},
            {"term": "?.", "definition": "Appel sécurisé : ne s'exécute que si non null."},
            {"term": "??", "definition": "Fournit une valeur de repli si null."},
        ],
        explanation=(
            "`String name = 'Awa';` ne peut pas être null. "
            "`String? nickname;` peut être null. "
            "`print(nickname ?? 'Sans pseudo');` affiche un défaut si nickname est null."
        ),
        examples=[
            {
                "title": "Opérateurs null-aware",
                "code": (
                    "void main() {\n"
                    "  String? city;\n"
                    "  print(city ?? 'Ville inconnue');\n"
                    "  print(city?.toUpperCase());\n"
                    "}\n"
                ),
                "commentary": "?? fournit un fallback. ?. évite d'appeler une méthode sur null.",
            }
        ],
        line_by_line=[
            {"line": "String? city;", "explanation": "Variable nullable non initialisée => null."},
            {"line": "city ?? 'Ville inconnue'", "explanation": "Utilise le fallback car city est null."},
            {"line": "city?.toUpperCase()", "explanation": "Renvoie null sans planter."},
        ],
        common_errors=[
            "Utiliser une valeur nullable sans contrôle.",
            "Abuser de ! (bang) sans garantie.",
            "Oublier le ? dans le type nullable.",
        ],
        best_practices=[
            "Préfère les types non-nullables quand c'est possible.",
            "Utilise ?? et ?. avant !.",
            "Ne mets ! que si tu es certain que la valeur existe.",
        ],
        summary=[
            "Null safety sépare nullables et non-nullables.",
            "?. et ?? sont tes outils principaux.",
            "! est un dernier recours.",
        ],
        guided_exercise={
            "title": "Exercice guidé",
            "statement": "Déclare String? email et affiche 'non renseigné' s'il est null.",
        },
        autonomous_exercise={
            "title": "Exercice autonome",
            "statement": "Écris une fonction greet(String? name) qui dit Bonjour avec un fallback.",
        },
        checkpoint_question="Que fait l'opérateur ?? ?",
        exam_tips=["Null safety est un thème moderne très fréquent."],
    ),
    (7, "async et await"): lesson(
        introduction=(
            "async/await gère les opérations asynchrones (réseau, fichiers, délais) "
            "sans bloquer toute l'application."
        ),
        analogy="Tu commandes un plat (Future). Tu continues à discuter, puis await récupère le plat quand il arrive.",
        definitions=[
            {"term": "Future", "definition": "Promesse d'une valeur disponible plus tard."},
            {"term": "async", "definition": "Marque une fonction qui peut utiliser await."},
            {"term": "await", "definition": "Attend le résultat d'un Future."},
        ],
        explanation=(
            "`Future<String> fetchName() async { ... return 'Awa'; }` "
            "Puis `final name = await fetchName();`. "
            "Sans await, tu manipules le Future lui-même, pas la valeur finale."
        ),
        examples=[
            {
                "title": "Future simple",
                "code": (
                    "Future<String> load() async {\n"
                    "  await Future.delayed(Duration(milliseconds: 200));\n"
                    "  return 'Données prêtes';\n"
                    "}\n\n"
                    "Future<void> main() async {\n"
                    "  final data = await load();\n"
                    "  print(data);\n"
                    "}\n"
                ),
                "commentary": "main attend la fin de load() avant d'afficher le résultat.",
            }
        ],
        line_by_line=[
            {"line": "Future<String> load() async {", "explanation": "Fonction asynchrone qui renverra une String."},
            {"line": "await Future.delayed(...);", "explanation": "Simule une attente."},
            {"line": "final data = await load();", "explanation": "Récupère la valeur quand elle est prête."},
        ],
        common_errors=[
            "Oublier async sur une fonction qui utilise await.",
            "Oublier await et afficher Instance of Future.",
            "Bloquer inutilement alors qu'un Future suffit.",
        ],
        best_practices=[
            "Utilise try/catch autour des await risqués.",
            "Nomme clairement les fonctions async : fetchUser, loadCourses.",
            "Gère les états loading/error/success en UI Flutter.",
        ],
        summary=[
            "Future représente une valeur future.",
            "async/await simplifie le code asynchrone.",
            "Toujours await pour obtenir la valeur.",
        ],
        guided_exercise={
            "title": "Exercice guidé",
            "statement": "Écris une fonction async qui attend 300ms puis renvoie 'OK'.",
        },
        autonomous_exercise={
            "title": "Exercice autonome",
            "statement": "Simule deux chargements successifs avec await et affiche leurs résultats.",
        },
        checkpoint_question="Que se passe-t-il si tu oublies await devant un Future ?",
        exam_tips=["Relie toujours Future, async et await dans ta réponse."],
    ),
    (8, "MaterialApp"): lesson(
        introduction=(
            "MaterialApp est le widget racine le plus courant d'une app Flutter Material. "
            "Il configure thème, navigation et l'écran de départ."
        ),
        analogy="C'est le cadre de l'application : titre, thème, page d'accueil.",
        definitions=[
            {"term": "MaterialApp", "definition": "Widget applicatif qui configure une app Material Design."},
            {"term": "home", "definition": "Écran affiché au démarrage."},
        ],
        explanation=(
            "Typiquement : `runApp(MaterialApp(home: Scaffold(...)));`. "
            "MaterialApp fournit la navigation, les thèmes et les localisations. "
            "Sans lui (ou équivalent), beaucoup de widgets Material manquent de contexte."
        ),
        examples=[
            {
                "title": "App minimale",
                "code": (
                    "import 'package:flutter/material.dart';\n\n"
                    "void main() {\n"
                    "  runApp(const MaterialApp(\n"
                    "    home: Scaffold(\n"
                    "      body: Center(child: Text('Flutter Learning Studio')),\n"
                    "    ),\n"
                    "  ));\n"
                    "}\n"
                ),
                "commentary": "runApp démarre l'UI. MaterialApp définit l'app. Scaffold structure l'écran.",
            }
        ],
        line_by_line=[
            {"line": "runApp(...)", "explanation": "Attache le widget racine à l'écran."},
            {"line": "MaterialApp(", "explanation": "Configure l'application Material."},
            {"line": "home: Scaffold(", "explanation": "Définit la première page visible."},
        ],
        common_errors=[
            "Oublier MaterialApp et utiliser des widgets Material isolés.",
            "Mettre plusieurs MaterialApp inutilement.",
            "Confondre MaterialApp et Scaffold.",
        ],
        best_practices=[
            "Un seul MaterialApp racine en général.",
            "Centralise theme et routes.",
            "Garde home simple au début.",
        ],
        summary=[
            "MaterialApp configure l'application.",
            "home définit l'écran initial.",
            "Il s'utilise avec runApp.",
        ],
        guided_exercise={
            "title": "Exercice guidé",
            "statement": "Explique le rôle de home dans MaterialApp avec un exemple mental.",
        },
        autonomous_exercise={
            "title": "Exercice autonome",
            "statement": "Décris une arborescence MaterialApp > Scaffold > Center > Text.",
        },
        checkpoint_question="Quelle est la différence entre MaterialApp et Scaffold ?",
        exam_tips=["Question classique Flutter débutant/intermédiaire."],
    ),
    (9, "Row"): lesson(
        introduction="Row place ses enfants horizontalement, de gauche à droite.",
        analogy="Comme des livres rangés côte à côte sur une étagère.",
        definitions=[
            {"term": "Row", "definition": "Layout horizontal."},
            {"term": "MainAxisAlignment", "definition": "Alignement sur l'axe horizontal dans une Row."},
        ],
        explanation=(
            "`Row(children: [Text('A'), Text('B')])` affiche A puis B sur la même ligne. "
            "Utilise MainAxisAlignment et CrossAxisAlignment pour contrôler l'espace. "
            "Si ça déborde, envisage Expanded/Flexible ou un scroll horizontal."
        ),
        examples=[
            {
                "title": "Row simple",
                "code": (
                    "Row(\n"
                    "  mainAxisAlignment: MainAxisAlignment.spaceBetween,\n"
                    "  children: const [\n"
                    "    Text('Dart'),\n"
                    "    Text('Flutter'),\n"
                    "  ],\n"
                    ")\n"
                ),
                "commentary": "Les deux textes sont séparés aux extrémités de la ligne.",
            }
        ],
        line_by_line=[
            {"line": "Row(", "explanation": "Crée un layout horizontal."},
            {
                "line": "mainAxisAlignment: MainAxisAlignment.spaceBetween,",
                "explanation": "Espace les enfants entre début et fin.",
            },
        ],
        common_errors=[
            "Débordement horizontal (RenderFlex overflow).",
            "Confondre Row (horizontal) et Column (vertical).",
            "Oublier Expanded quand un enfant doit prendre l'espace restant.",
        ],
        best_practices=[
            "Surveille les overflows.",
            "Utilise Expanded pour les enfants flexibles.",
            "Compose Row + Column pour des layouts réels.",
        ],
        summary=[
            "Row = horizontal.",
            "Column = vertical.",
            "MainAxisAlignment contrôle la répartition.",
        ],
        guided_exercise={
            "title": "Exercice guidé",
            "statement": "Décris une Row avec une icône à gauche et un texte à droite.",
        },
        autonomous_exercise={
            "title": "Exercice autonome",
            "statement": "Imagine une barre de profil : avatar, nom, bouton. Quelle structure Row/Column ?",
        },
        checkpoint_question="Quel widget utilise-t-on pour aligner horizontalement ?",
        exam_tips=["Row/Column/Expanded reviennent tout le temps."],
    ),
    (9, "Column"): lesson(
        introduction="Column empile ses enfants verticalement, de haut en bas.",
        analogy="Comme une pile d'assiettes.",
        definitions=[
            {"term": "Column", "definition": "Layout vertical."},
            {"term": "CrossAxisAlignment", "definition": "Alignement transversal (horizontal dans une Column)."},
        ],
        explanation=(
            "Column est le layout le plus fréquent pour structurer un écran : titre, texte, bouton. "
            "Combine-la avec Padding, SizedBox et Expanded."
        ),
        examples=[
            {
                "title": "Column de base",
                "code": (
                    "Column(\n"
                    "  crossAxisAlignment: CrossAxisAlignment.start,\n"
                    "  children: const [\n"
                    "    Text('Titre'),\n"
                    "    SizedBox(height: 8),\n"
                    "    Text('Sous-titre'),\n"
                    "  ],\n"
                    ")\n"
                ),
                "commentary": "Les enfants sont empilés et alignés à gauche.",
            }
        ],
        line_by_line=[
            {"line": "Column(", "explanation": "Crée un layout vertical."},
            {"line": "SizedBox(height: 8),", "explanation": "Ajoute un espace vertical fixe."},
        ],
        common_errors=[
            "Overflow vertical sur petit écran.",
            "Trop de Column imbriquées sans besoin.",
            "Oublier l'espacement entre éléments.",
        ],
        best_practices=[
            "Ajoute SizedBox/Padding pour aérer.",
            "Utilise SingleChildScrollView si contenu long.",
            "Garde une hiérarchie simple.",
        ],
        summary=[
            "Column empile verticalement.",
            "CrossAxisAlignment ajuste l'alignement horizontal.",
            "Souvent combinée avec Row.",
        ],
        guided_exercise={
            "title": "Exercice guidé",
            "statement": "Décris une Column titre + image + bouton.",
        },
        autonomous_exercise={
            "title": "Exercice autonome",
            "statement": "Propose la structure d'une carte cours : titre, progression, bouton Continuer.",
        },
        checkpoint_question="Quelle est la différence entre Row et Column ?",
        exam_tips=["Sache justifier Row vs Column sur un schéma d'UI."],
    ),
    (12, "StatefulWidget"): lesson(
        introduction=(
            "StatefulWidget sert quand l'UI doit changer au fil du temps : compteur, formulaire, chargement. "
            "L'état vit dans un objet State séparé."
        ),
        analogy="StatelessWidget = photo figée. StatefulWidget = vidéo qui peut évoluer.",
        definitions=[
            {"term": "State", "definition": "Données mutables qui influencent le rendu."},
            {"term": "setState", "definition": "Signale à Flutter de reconstruire le widget après un changement."},
        ],
        explanation=(
            "Tu crées une classe qui étend StatefulWidget et une classe State associée. "
            "Quand une valeur change, appelle setState(() { ... }). "
            "Sans setState, la donnée change peut-être en mémoire mais l'UI ne se redessine pas."
        ),
        examples=[
            {
                "title": "Compteur",
                "code": (
                    "class CounterPage extends StatefulWidget {\n"
                    "  const CounterPage({super.key});\n"
                    "  @override\n"
                    "  State<CounterPage> createState() => _CounterPageState();\n"
                    "}\n\n"
                    "class _CounterPageState extends State<CounterPage> {\n"
                    "  int count = 0;\n"
                    "  @override\n"
                    "  Widget build(BuildContext context) {\n"
                    "    return Text('$count');\n"
                    "  }\n"
                    "}\n"
                ),
                "commentary": "count appartient à l'État. Un setState permettra d'afficher la nouvelle valeur.",
            }
        ],
        line_by_line=[
            {"line": "createState()", "explanation": "Crée l'objet State durable."},
            {"line": "int count = 0;", "explanation": "État mutable du widget."},
            {"line": "build(...)", "explanation": "Construit l'UI à partir de l'état courant."},
        ],
        common_errors=[
            "Modifier une variable sans setState.",
            "Mettre un état trop haut ou trop bas dans l'arbre.",
            "Utiliser StatefulWidget partout alors qu'un Stateless suffit.",
        ],
        best_practices=[
            "Réserve StatefulWidget aux vrais changements d'UI.",
            "Garde l'état local le plus près possible de son usage.",
            "Pour un état global, plus tard : Provider/Riverpod.",
        ],
        summary=[
            "StatefulWidget = UI dynamique.",
            "State conserve les données.",
            "setState déclenche le rebuild.",
        ],
        guided_exercise={
            "title": "Exercice guidé",
            "statement": "Explique pourquoi un compteur a besoin de setState.",
        },
        autonomous_exercise={
            "title": "Exercice autonome",
            "statement": "Décris l'état nécessaire pour un champ texte + message d'erreur de validation.",
        },
        checkpoint_question="À quoi sert setState() ?",
        exam_tips=["Comparer StatelessWidget et StatefulWidget est quasi certain."],
    ),
    (12, "setState()"): lesson(
        introduction=(
            "setState dit à Flutter : 'mes données ont changé, reconstruis ce State'. "
            "C'est le mécanisme local le plus important à comprendre avant Provider."
        ),
        analogy="Tu modifies un tableau blanc puis tu demandes à la classe de regarder à nouveau.",
        definitions=[
            {"term": "Rebuild", "definition": "Nouvelle exécution de build() pour rafraîchir l'UI."},
        ],
        explanation=(
            "Toujours changer l'état à l'intérieur de setState : "
            "`setState(() { count++; });`. "
            "Ne fais pas de travail long dans setState. "
            "Le framework planifie un rebuild efficace de la sous-arborescence concernée."
        ),
        examples=[
            {
                "title": "Incrément",
                "code": "setState(() {\n  count++;\n});\n",
                "commentary": "count change et l'UI sera reconstruite avec la nouvelle valeur.",
            }
        ],
        line_by_line=[
            {"line": "setState(() {", "explanation": "Déclare qu'un changement d'état arrive."},
            {"line": "count++;", "explanation": "Met à jour la donnée."},
            {"line": "});", "explanation": "Ferme le callback ; Flutter planifie le rebuild."},
        ],
        common_errors=[
            "Appeler setState après dispose.",
            "Oublier setState et s'étonner que l'UI ne bouge pas.",
            "Faire une requête réseau directement dans setState.",
        ],
        best_practices=[
            "Uniquement les changements d'état synchrones et locaux.",
            "Appelle setState seulement si le widget est encore monté.",
            "Factorise la logique hors du callback si elle devient complexe.",
        ],
        summary=[
            "setState lie données et UI.",
            "Il déclenche build().",
            "Il reste local au State.",
        ],
        guided_exercise={
            "title": "Exercice guidé",
            "statement": "Écris le setState qui bascule un bool isOpen de false à true.",
        },
        autonomous_exercise={
            "title": "Exercice autonome",
            "statement": "Liste 3 cas UI qui nécessitent setState et 3 cas qui n'en ont pas besoin.",
        },
        checkpoint_question="Que se passe-t-il si tu changes une variable d'état sans setState ?",
        exam_tips=["Réponds avec : changement mémoire vs rebuild UI."],
    ),
}


TOPIC_BANK: dict[str, dict] = {
    "string": {
        "focus": "les chaînes de caractères",
        "code": "void main() {\n  String message = 'Hello';\n  print(message.toUpperCase());\n}\n",
        "question": "Comment concaténer deux String en Dart ?",
    },
    "int": {
        "focus": "les entiers",
        "code": "void main() {\n  int a = 7;\n  int b = 3;\n  print(a + b);\n}\n",
        "question": "Quelle est la différence entre int et double ?",
    },
    "double": {
        "focus": "les nombres décimaux",
        "code": "void main() {\n  double price = 19.99;\n  print(price * 2);\n}\n",
        "question": "Quand utiliser double plutôt que int ?",
    },
    "bool": {
        "focus": "les booléens",
        "code": "void main() {\n  bool ready = true;\n  print(!ready);\n}\n",
        "question": "Quelles valeurs un bool peut-il prendre ?",
    },
    "map": {
        "focus": "les maps clé/valeur",
        "code": (
            "void main() {\n"
            "  final user = {'name': 'Awa', 'age': 20};\n"
            "  print(user['name']);\n"
            "}\n"
        ),
        "question": "Comment accéder à une valeur dans une Map ?",
    },
    "set": {
        "focus": "les ensembles sans doublons",
        "code": "void main() {\n  final tags = <String>{'dart', 'flutter', 'dart'};\n  print(tags);\n}\n",
        "question": "Quelle est la particularité d'un Set ?",
    },
    "widget": {
        "focus": "la composition d'interface Flutter",
        "code": "Text('Bonjour')\n",
        "question": "Pourquoi dit-on que tout est widget en Flutter ?",
    },
    "scaffold": {
        "focus": "la structure visuelle d'un écran",
        "code": "Scaffold(\n  appBar: AppBar(title: Text('Cours')),\n  body: Center(child: Text('Contenu')),\n)\n",
        "question": "Cite 3 propriétés importantes de Scaffold.",
    },
}


def _match_topic(title: str) -> dict | None:
    lower = title.lower()
    for key, value in TOPIC_BANK.items():
        if key in lower:
            return value
    return None


def _code_signals(code: str) -> list[str]:
    signals: list[str] = []
    lower = code.lower()
    if "print(" in lower:
        signals.append("Lis chaque `print` : c’est la preuve observable du comportement.")
    if re.search(r"\bif\b", code) or "else" in lower:
        signals.append("Repère la condition et prédits quelle branche s’exécute selon les valeurs.")
    if re.search(r"\bfor\b", code) or "while" in lower:
        signals.append("Suis le compteur d’itérations pour prédire combien de fois le corps s’exécute.")
    if "class " in code:
        signals.append("Identifie champs, constructeur et méthodes avant d’instancier.")
    if any(token in code for token in ("Future", "async", "await", "then(")):
        signals.append("L’exécution est asynchrone : note l’ordre réel des messages affichés.")
    if "setState" in code:
        signals.append("`setState` programme un rebuild : l’UI reflète le nouvel état après l’appel.")
    if "Navigator." in code:
        signals.append("La navigation empile une nouvelle route : retiens `push` / `pop` pour l’oral.")
    if any(token in code for token in ("Row(", "Column(", "Stack(", "Scaffold(", "ListView")):
        signals.append("Visualise l’arbre de widgets : parent → enfants → contraintes de layout.")
    if "final " in code or "const " in code:
        signals.append("Distingue ce qui est immuable (`final` / `const`) de ce qui peut changer.")
    if "?" in code or "??" in code or "?." in code:
        signals.append("Surveille le null safety : `?`, `??` et `?.` évitent les plantages.")
    return signals


def _literal_bindings(code: str) -> dict[str, str]:
    """Valeurs littérales simples déclarées dans le code (pour prédire print)."""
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

    # Interpolation : '$x ...' ou "${x}"
    if "$" in expr:
        preview = expr.strip("'\"")
        for name, val in bindings.items():
            preview = preview.replace(f"${{{name}}}", val).replace(f"${name}", val)
        # Calculs simples du type '$total' où total = a * b déjà lié
        if "$" not in preview:
            return preview
        # Tente notes * pages dans une assignation utilisée dans le print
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
        return None  # Trop ambigu : mieux vaut ne rien inventer

    # Expression arithmétique pure
    if re.fullmatch(r"[\d\s\+\-\*/\(\)\.]+", expr):
        try:
            return str(eval(expr))  # noqa: S307 — pédagogique, expression contrôlée
        except Exception:
            return expr

    # Identifiant seul
    if re.fullmatch(r"[A-Za-z_]\w*", expr) and expr in bindings:
        return bindings[expr]

    return expr


def _active_print_exprs(code: str) -> list[str]:
    """
    Retourne les print réellement atteignables.
    Pour un if/else simple sur une comparaison numérique littérale, ne garde qu'une branche.
    """
    # if (name op number) { print('A'); } else { print('B'); }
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

    return re.findall(r"print\((.+?)\);", code, flags=re.DOTALL)[:6]


def _guess_expected_output(code: str) -> str | None:
    bindings = _literal_bindings(code or "")
    prints = _active_print_exprs(code or "")
    if not prints:
        return None
    previews: list[str] = []
    for expr in prints:
        resolved = _resolve_print_expr(expr, bindings, code or "")
        if resolved is not None:
            previews.append(resolved)
    if not previews:
        return None
    return "\n".join(previews)


def _strip_trailing_punct(text: str) -> str:
    return text.rstrip().rstrip(";,{").strip()


def _explain_print_arg(arg: str) -> str:
    arg = " ".join(arg.split()).strip()
    if "$" in arg or "${" in arg:
        # Extrait les noms interpolés pour une explication concrète.
        names = re.findall(r"\$\{?([A-Za-z_]\w*)\}?", arg)
        names = [n for n in names if n]
        if names:
            joined = ", ".join(f"`${n}` → valeur de `{n}`" for n in names)
            return (
                f"affiche la chaîne interpolée {arg} : {joined}. "
                "Le texte fixe reste tel quel, les variables sont remplacées à l’exécution"
            )
        return (
            f"affiche {arg} avec interpolation : chaque `$variable` est remplacée "
            "par sa valeur au moment de l’exécution"
        )
    if (arg.startswith("'") and arg.endswith("'")) or (arg.startswith('"') and arg.endswith('"')):
        return f"affiche exactement le texte {arg} dans la console"
    return f"évalue l’expression `{arg}` puis affiche son résultat dans la console"


def _explain_condition(cond: str) -> str:
    cond = " ".join(cond.split()).strip()
    mapping = [
        (r"(.+?)\s*>=\s*(.+)", "est supérieur ou égal à"),
        (r"(.+?)\s*<=\s*(.+)", "est inférieur ou égal à"),
        (r"(.+?)\s*==\s*(.+)", "est égal à"),
        (r"(.+?)\s*!=\s*(.+)", "est différent de"),
        (r"(.+?)\s*>\s*(.+)", "est strictement supérieur à"),
        (r"(.+?)\s*<\s*(.+)", "est strictement inférieur à"),
    ]
    for pattern, label in mapping:
        m = re.match(pattern, cond)
        if m:
            left, right = m.group(1).strip(), m.group(2).strip()
            return f"teste si `{left}` {label} `{right}`"
    if "&&" in cond:
        return f"exige que les deux parties soient vraies : `{cond}`"
    if "||" in cond:
        return f"accepte que l’une des parties soit vraie : `{cond}`"
    if cond.startswith("!"):
        return f"inverse le booléen `{cond[1:].strip()}` (vrai devient faux et inversement)"
    return f"évalue la condition `{cond}` (vrai ou faux)"


def _explain_declaration(compact: str) -> str | None:
    # const name = value;
    m = re.match(
        r"^(const|final|var|late)\s+(?:([A-Za-z_]\w*(?:<[^>]+>)?\??)\s+)?([A-Za-z_]\w*)\s*=\s*(.+)$",
        compact,
    )
    if m:
        kind, typ, name, value = m.group(1), m.group(2), m.group(3), _strip_trailing_punct(m.group(4))
        if kind == "const":
            return (
                f"Crée la constante de compilation `{name}`"
                + (f" (type {typ})" if typ else "")
                + f" avec la valeur `{value}`. Impossible de la changer plus tard, même à l’exécution."
            )
        if kind == "final":
            return (
                f"Crée la variable `{name}`"
                + (f" de type {typ}" if typ else "")
                + f" initialisée une seule fois avec `{value}`. Tu ne pourras plus la réassigner."
            )
        if kind == "late":
            return (
                f"Déclare `{name}` en `late`"
                + (f" ({typ})" if typ else "")
                + f" : elle sera initialisée plus tard (ici hint : `{value}`)."
            )
        return (
            f"Déclare `{name}` avec `var`"
            + (f" (inféré / {typ})" if typ else " (type inféré par Dart)")
            + f" et lui donne `{value}`."
        )

    # Type name = value;  or Type? name;
    m = re.match(
        r"^([A-Za-z_]\w*(?:<[^>]+>)?\??)\s+([A-Za-z_]\w*)\s*(?:=\s*(.+))?$",
        compact,
    )
    if m:
        typ, name, value = m.group(1), m.group(2), m.group(3)
        if value is None:
            nullable = typ.endswith("?")
            return (
                f"Champ / variable `{name}` de type `{typ}`"
                + (
                    " : nullable, vaut `null` tant que tu ne l’assignes pas."
                    if nullable
                    else " : devra être initialisé (constructeur ou affectation)."
                )
            )
        value = _strip_trailing_punct(value)
        return f"Déclare `{name}` explicitement en `{typ}` et l’initialise avec `{value}`."
    return None


def _explain_code_line(raw: str, title: str) -> str:
    """Explique concrètement ce que FAIT cette ligne (identifiants + valeurs réels)."""
    line = raw.strip()
    compact = _strip_trailing_punct(" ".join(line.split()))
    if not compact:
        return "Ligne vide : sert seulement à aérer la lecture."

    if compact.startswith("//"):
        note = compact[2:].strip() or "rappel"
        return f"Commentaire (non exécuté) : {note}."

    if compact.startswith("import "):
        lib = compact[len("import ") :].strip().strip("';'")
        return f"Importe la bibliothèque `{lib}` pour utiliser ses classes et fonctions dans ce fichier."

    if re.match(r"^void\s+main\s*\(", compact):
        return (
            "C’est le point d’entrée : Dart démarre toujours ici. "
            "Tout le reste du programme est lancé depuis `main`."
        )

    if compact.startswith("@override"):
        return (
            "Annotation `@override` : on remplace volontairement une méthode héritée "
            "(souvent `build` pour un widget Flutter)."
        )

    m = re.match(r"^class\s+([A-Za-z_]\w*)(?:\s+extends\s+([A-Za-z_]\w*))?", compact)
    if m:
        name, parent = m.group(1), m.group(2)
        if parent:
            return (
                f"Déclare la classe `{name}` qui hérite de `{parent}`. "
                f"Tu pourras créer des objets `{name}` et réutiliser le comportement de `{parent}`."
            )
        return f"Déclare la classe `{name}` : un modèle (données + comportements) réutilisable."

    # Méthode / fonction : Type name(...) {  ou  Type name(...) =>
    m = re.match(
        r"^(?:static\s+)?(?:Future<[^>]+>|void|[A-Za-z_]\w*(?:<[^>]+>)?\??)\s+"
        r"([A-Za-z_]\w*)\s*\((.*)\)\s*(?:async\s*)?(?:\{|=>)?$",
        compact,
    )
    if m and m.group(1) not in {"if", "for", "while", "switch"}:
        fname, params = m.group(1), m.group(2).strip()
        async_bit = " asynchrone (`async`)" if "async" in line else ""
        if "=>" in line:
            body = line.split("=>", 1)[1].strip()
            body = _strip_trailing_punct(body)
            if compact.startswith("void ") or re.match(r"^void\s+", compact):
                return (
                    f"Méthode fléchée `{fname}({params})`{async_bit} : "
                    f"à chaque appel elle exécute `{body}` (effet, pas de valeur renvoyée)."
                )
            return (
                f"Fonction fléchée `{fname}({params})`{async_bit} : "
                f"elle calcule et renvoie directement `{body}`."
            )
        return (
            f"Déclare la fonction `{fname}({params})`{async_bit}. "
            "Le bloc qui suit contient les instructions exécutées à chaque appel."
        )

    # Constructeur Style: Name({required this.x}) ou Name(this.x)
    m = re.match(r"^([A-Za-z_]\w*)\s*\((.*)\)\s*(?::.*)?$", compact)
    if m and m.group(1)[0].isupper():
        cname, params = m.group(1), m.group(2).strip()
        return (
            f"Constructeur de `{cname}` : à l’instanciation, il reçoit `{params or '…'}` "
            "et initialise l’objet."
        )

    if compact.startswith("setState"):
        inner = ""
        m = re.search(r"setState\s*\(\s*\(\)\s*\{?\s*(.*)$", compact)
        if m:
            inner = _strip_trailing_punct(m.group(1))
        detail = f" Ici, le nouvel état est préparé via `{inner}`." if inner else ""
        return (
            "`setState` dit à Flutter : « l’état a changé, reconstruis l’UI ». "
            "Sans cet appel, l’écran ne se mettrait pas à jour."
            + detail
        )

    if compact.startswith("} else if"):
        m = re.match(r"^\}?\s*else\s+if\s*\((.+)\)\s*\{?$", compact)
        cond = m.group(1) if m else "…"
        return (
            f"Sinon, si une autre condition est vraie : {_explain_condition(cond)}. "
            "Cette branche ne s’exécute que si les `if` précédents étaient faux."
        )

    if compact.startswith("} else") or compact == "else":
        return (
            "Branche `else` : s’exécute seulement si toutes les conditions `if` / `else if` "
            "précédentes étaient fausses."
        )

    if compact.startswith("if "):
        m = re.match(r"^if\s*\((.+)\)\s*\{?$", compact)
        cond = m.group(1) if m else compact[3:]
        return (
            f"On teste si {_explain_condition(cond)}. "
            "Si oui, on entre dans le bloc ; sinon on enchaîne sur `else` ou la suite."
        )

    if compact.startswith("for "):
        # for (var i = 0; i < n; i++)
        m = re.match(
            r"^for\s*\(\s*(?:var|int|final)?\s*([A-Za-z_]\w*)\s*=\s*([^;]+);\s*([^;]+);\s*(.+)\)",
            compact,
        )
        if m:
            var, start, cond, step = (
                m.group(1),
                m.group(2).strip(),
                m.group(3).strip(),
                m.group(4).strip(),
            )
            return (
                f"Boucle `for` : `{var}` part de `{start}`, continue tant que `{cond}`, "
                f"et avance avec `{step}`. Le corps se répète à chaque tour."
            )
        m = re.match(
            r"^for\s*\(\s*(?:var|final|const)?\s*([A-Za-z_]\w*)\s+in\s+(.+)\)",
            compact,
        )
        if m:
            var, iterable = m.group(1), _strip_trailing_punct(m.group(2))
            return (
                f"Boucle `for-in` : pour chaque élément de `{iterable}`, "
                f"la variable `{var}` prend sa valeur et le corps s’exécute."
            )
        return f"Boucle `for` : répète le bloc suivant selon `{compact}`."

    if compact.startswith("while "):
        m = re.match(r"^while\s*\((.+)\)\s*\{?$", compact)
        cond = m.group(1) if m else "…"
        return (
            f"Boucle `while` : tant que {_explain_condition(cond)}, "
            "le corps se répète. Attention à faire évoluer la condition pour éviter une boucle infinie."
        )

    if compact.startswith("switch "):
        m = re.match(r"^switch\s*\((.+)\)\s*\{?$", compact)
        expr = m.group(1) if m else "…"
        return f"Aiguillage `switch` sur `{expr}` : chaque `case` traite une valeur possible."

    if compact.startswith("case ") or compact.startswith("default"):
        return f"Branche du `switch` : `{compact}` — exécutée quand la valeur correspond."

    if compact.startswith("return "):
        value = _strip_trailing_punct(compact[len("return ") :])
        return f"On renvoie `{value}` à l’appelant, et la fonction s’arrête là."

    if compact == "return":
        return "On quitte la fonction sans renvoyer de valeur (`void`)."

    if compact.startswith("await "):
        expr = _strip_trailing_punct(compact[len("await ") :])
        return (
            f"Attend la fin de l’opération asynchrone `{expr}` avant de continuer. "
            "Sans `await`, tu manipulerais un `Future` pas encore résolu."
        )

    if compact.startswith("throw ") or compact.startswith("rethrow"):
        return f"Signale une erreur : `{compact}`. L’exécution saute vers un `catch` s’il existe."

    if "print(" in compact:
        m = re.search(r"print\((.*)\)\s*$", compact)
        arg = m.group(1) if m else "…"
        return f"On affiche le résultat pour le vérifier : `print` {_explain_print_arg(arg)}."

    # Appel Navigator / runApp / etc.
    if compact.startswith("runApp("):
        m = re.search(r"runApp\((.+)\)\s*$", compact)
        widget = m.group(1) if m else "…"
        return f"`runApp` attache le widget racine `{widget}` et démarre l’interface Flutter."

    if "Navigator.push" in compact:
        return (
            "`Navigator.push` empile un nouvel écran sur la pile de navigation. "
            "L’utilisateur pourra revenir avec `pop`."
        )
    if "Navigator.pop" in compact:
        return "`Navigator.pop` retire l’écran courant et revient à l’écran précédent."

    if "MaterialPageRoute" in compact:
        return (
            "`MaterialPageRoute` décrit la transition Material vers le prochain écran "
            "(le `builder` construit la page cible)."
        )

    # Widgets fréquents
    for widget, meaning in [
        ("MaterialApp(", "configure l’app Material (thème, navigation, page d’accueil)"),
        ("Scaffold(", "structure l’écran (AppBar, body, FloatingActionButton…)"),
        ("AppBar(", "barre du haut de l’écran"),
        ("Center(", "centre son enfant dans l’espace disponible"),
        ("Column(", "empile les enfants verticalement"),
        ("Row(", "aligne les enfants horizontalement"),
        ("ListView(", "liste scrollable d’enfants"),
        ("Container(", "boîte de mise en page (padding, couleur, taille…)"),
        ("Text(", "affiche un texte à l’écran"),
        ("Icon(", "affiche une icône Material"),
        ("ElevatedButton(", "bouton surélevé cliquable"),
        ("TextButton(", "bouton texte cliquable"),
        ("FutureBuilder(", "reconstruit l’UI selon l’état d’un `Future` (loading / data / error)"),
        ("StreamBuilder(", "reconstruit l’UI à chaque nouvelle valeur d’un `Stream`"),
        ("Padding(", "ajoute de l’espace autour de son enfant"),
        ("SizedBox(", "impose une largeur/hauteur (ou un espace fixe)"),
        ("Expanded(", "occupe l’espace restant dans un `Row`/`Column`"),
        ("Flexible(", "partage l’espace restant avec un facteur de flexibilité"),
        ("Stack(", "superpose les enfants les uns sur les autres"),
        ("Positioned(", "place un enfant à des coordonnées précises dans un `Stack`"),
    ]:
        if widget in compact:
            name = widget[:-1]
            return f"Crée un widget `{name}` : {meaning}."

    # Assignation simple : name = value
    m = re.match(r"^([A-Za-z_]\w*(?:\.[A-Za-z_]\w*)?)\s*([+\-*/]?=)\s*(.+)$", compact)
    if m:
        target, op, value = m.group(1), m.group(2), _strip_trailing_punct(m.group(3))
        if op == "=":
            return f"`{target}` prend la valeur `{value}`."
        return f"On met à jour `{target}` avec `{op}` et `{value}` (souvent une accumulation)."

    # ?? / ?. 
    if "??" in compact:
        return (
            f"Opérateur `??` dans `{compact}` : si la partie gauche est `null`, "
            "on prend la valeur de droite (repli / fallback)."
        )
    if "?." in compact:
        return (
            f"Appel conditionnel `?.` dans `{compact}` : si l’objet est `null`, "
            "l’appel est ignoré et le résultat vaut `null` (pas de crash)."
        )

    decl = _explain_declaration(compact)
    if decl:
        return decl

    # Appel de méthode générique : obj.method(args) ou function(args)
    m = re.match(r"^([A-Za-z_]\w*(?:\.[A-Za-z_]\w*)*)\((.*)\)\s*$", compact)
    if m:
        callee, args = m.group(1), m.group(2).strip()
        if args:
            return f"On appelle `{callee}` avec `{args}` : c’est ici que le comportement se déclenche."
        return f"On appelle `{callee}()` sans argument : la fonction / méthode s’exécute."

    # children: [...]
    if compact.startswith("children:"):
        return (
            "`children` : liste des widgets enfants placés dans le parent "
            "(ordre = ordre d’affichage)."
        )
    if re.match(r"^[A-Za-z_]\w*\s*:", compact):
        key, _, val = compact.partition(":")
        return (
            f"Paramètre nommé `{key.strip()}` avec la valeur `{val.strip() or '…'}` "
            "passé au constructeur / widget parent."
        )

    if compact in {")", ")", ");", "},", "]", "],"}:
        return "On ferme ici le bloc ouvert plus haut (appel, liste ou widget)."

    return (
        f"Ici, `{compact}` fait avancer l’exemple sur « {title} ». "
        "Dis à voix haute ce qui changerait si tu retirais cette ligne."
    )


def _walkthrough_from_code(code: str, title: str, limit: int = 40) -> list[dict]:
    """Parcourt le vrai code et explique chaque ligne utile."""
    items: list[dict] = []
    for raw in code.splitlines():
        stripped = raw.strip()
        if not stripped:
            continue
        # Ignore les seules accolades / virgules isolées
        if stripped in {"{", "}", "},", "(", ")", ");", "[", "],", "],"}:
            continue
        items.append(
            {
                "line": stripped[:160],
                "explanation": _explain_code_line(stripped, title),
            }
        )
        if len(items) >= limit:
            break
    if not items:
        items = [
            {
                "line": "// (exemple vide)",
                "explanation": f"Aucun code à expliquer pour « {title} ».",
            }
        ]
    return items


def _merge_pack_hints(
    code_walkthrough: list[dict],
    pack_lines: list[dict],
) -> list[dict]:
    """Garde le parcours complet du code ; enrichit avec les hints packs s’ils matchent."""
    if not pack_lines:
        return code_walkthrough

    def norm(text: str) -> str:
        text = text.lower().replace("…", "").replace("...", "")
        text = re.sub(r"\s+", "", text)
        # Les hints packs souvent tronqués ("print(...)") → garde le motif utile.
        text = text.replace("()", "")
        return text

    hints: list[tuple[str, str]] = []
    for item in pack_lines:
        line = (item.get("line") or "").strip()
        expl = (item.get("explanation") or "").strip()
        if line and expl and "…" not in line and "..." not in line:
            hints.append((norm(line), expl))
        elif line and expl:
            # Motif tronqué : on n'écrase que si le début matche clairement.
            hints.append((norm(line.split("(")[0]), expl))

    merged: list[dict] = []
    for step in code_walkthrough:
        line = step["line"]
        explanation = step["explanation"]
        nline = norm(line)
        best: str | None = None
        best_score = 0
        for hint_line, hint_expl in hints:
            if not hint_line or len(hint_line) < 3:
                continue
            score = 0
            if nline == hint_line:
                score = 100
            elif hint_line in nline:
                score = 60 + min(len(hint_line), 30)
            elif nline.startswith(hint_line):
                score = 50 + min(len(hint_line), 30)
            if score > best_score:
                best_score = score
                best = hint_expl
        # N'injecte le hint pack que s'il matche vraiment ET apporte quelque chose.
        # L'explication auto (avec identifiants/valeurs) reste la source principale.
        if (
            best
            and best_score >= 80
            and best not in explanation
            and len(explanation) < 90
            and "`" not in explanation
        ):
            explanation = best if len(best) >= 70 else f"{best} {explanation}"
        merged.append({"line": line, "explanation": explanation})
    return merged


def _enrich_line_explanation(line: str, explanation: str, title: str) -> str:
    text = (explanation or "").strip()
    if not text:
        return _explain_code_line(line, title)
    # Si le pack a déjà une vraie explication, on la garde.
    if len(text) >= 50 and not text.endswith("Demande-toi : que se passe-t-il si cette ligne disparaît ?"):
        return text
    concrete = _explain_code_line(line, title)
    if text and text not in concrete and len(text) < 80:
        return f"{text} → {concrete}"
    return concrete


def _enrich_commentary(
    *,
    title: str,
    code: str,
    commentary: str | None,
    source: str = "",
    variant: str = "reference",
) -> str:
    """Narration « Ce que fait ce code » — comportement réel de l’exemple."""
    from courses.example_narrator import what_code_does

    _ = source
    return what_code_does(
        title,
        code,
        commentary=commentary,
        variant_index=2 if variant == "exam" else 1,
    )


def _enrich_why(
    *,
    title: str,
    code: str,
    why: str | None,
    variant: str = "reference",
) -> str:
    """Narration « Pourquoi cet exemple » — intention pédagogique concrète."""
    from courses.example_narrator import why_this_example

    return why_this_example(
        title,
        code,
        why=why,
        variant_index=2 if variant == "exam" else 1,
    )


def enrich_examples_content(content: dict, title: str, source: str = "") -> dict:
    """Réorganise et enrichit exemples + explications ligne par ligne."""
    examples = list(content.get("examples") or [])
    pack_lines = [
        item for item in (content.get("line_by_line") or []) if isinstance(item, dict)
    ]

    enriched_examples: list[dict] = []
    for idx, example in enumerate(examples):
        if not isinstance(example, dict) or not example.get("code"):
            continue
        code = example["code"]
        variant = "exam" if idx > 0 else "reference"

        # Toujours partir du VRAI code de l'exemple (chaque ligne expliquée).
        # Les "lines" packs ne servent que d'indices pédagogiques s'ils matchent une vraie ligne.
        auto_walkthrough = _walkthrough_from_code(code, title)
        provided = example.get("walkthrough")
        provided_hints = []
        if isinstance(provided, list) and provided:
            provided_hints = [
                {
                    "line": step.get("line", ""),
                    "explanation": step.get("explanation", ""),
                }
                for step in provided
                if isinstance(step, dict) and step.get("line") and step.get("explanation")
            ]
        hints = provided_hints + (pack_lines if idx == 0 else [])
        walkthrough = _merge_pack_hints(auto_walkthrough, hints)

        expected = example.get("expected_output") or _guess_expected_output(code)
        # Recalcule si la sortie legacy est encore brute ($var) ou multi-branches ambiguës
        if isinstance(expected, str) and (
            "$" in expected or "interpolation" in expected.lower() or " · " in expected
        ):
            expected = _guess_expected_output(code) or expected
        enriched_examples.append(
            {
                "title": example.get("title")
                or (f"Exemple {idx + 1} — {title}" if idx else f"Exemple de référence — {title}"),
                "code": code,
                "commentary": _enrich_commentary(
                    title=title,
                    code=code,
                    commentary=example.get("commentary"),
                    source=source if idx == 0 else "",
                    variant=variant,
                ),
                "expected_output": expected,
                "why": _enrich_why(
                    title=title,
                    code=code,
                    why=example.get("why"),
                    variant=variant,
                ),
                "walkthrough": walkthrough,
            }
        )

    if not enriched_examples:
        sample = (
            "void main() {\n"
            f"  print('Étudier: {title}');\n"
            "}\n"
        )
        enriched_examples = [
            {
                "title": f"Exemple de référence — {title}",
                "code": sample,
                "commentary": _enrich_commentary(
                    title=title,
                    code=sample,
                    commentary=None,
                    source=source,
                ),
                "expected_output": _guess_expected_output(sample),
                "why": f"Point de départ pour pratiquer « {title} ».",
                "walkthrough": _walkthrough_from_code(sample, title),
            }
        ]

    # line_by_line global = walkthrough du 1er exemple (compat + nav)
    primary_walkthrough = enriched_examples[0].get("walkthrough") or []
    return {
        **content,
        "examples": enriched_examples,
        "line_by_line": primary_walkthrough,
    }


def build_from_knowledge_base(title: str, module_title: str, module_order: int, entry: dict) -> dict:
    """Construit une leçon complète à partir d'une entrée knowledge_base enrichie (docs officielles)."""
    source = entry.get("source", "")
    lines = [{"line": line, "explanation": expl} for line, expl in entry.get("lines", [])]
    if not lines:
        lines = _walkthrough_from_code(entry.get("code") or "", title)

    exam_tips = [
        f"Module {module_order} — {module_title} : sois capable d'expliquer {title} à l'oral.",
        "Cite un exemple minimal et prédits son résultat.",
    ]
    if source:
        exam_tips.append(f"Référence officielle : {source}")

    ref_code = entry["code"]
    extra_code = entry.get("extra_code") or (
        "void main() {\n"
        f"  // Variante: applique {title} avec d'autres valeurs\n"
        f"  print('Entraînement: {title}');\n"
        "}\n"
    )

    definitions = list(entry.get("definitions") or [])
    if not definitions:
        definitions = [{"term": title, "definition": entry["definition"]}]
    definitions = [d for d in definitions if d.get("term") != "Application examen"]

    examples = [
        {
            "title": f"Exemple de référence — {title}",
            "code": ref_code,
            "commentary": entry.get("commentary")
            or (
                f"Exemple concret pour « {title} » : données, traitement, puis résultat affiché."
            ),
            "why": entry.get("why") or "",
            "expected_output": entry.get("code_output") or _guess_expected_output(ref_code),
            "walkthrough": lines,
        },
        {
            "title": f"Variante d'entraînement — {title}",
            "code": extra_code,
            "commentary": entry.get("extra_commentary")
            or (
                f"Même idée sous une autre forme pour « {title} ». "
                "Change une valeur et prédits ce qui s’affiche."
            ),
            "why": entry.get("extra_why") or "",
            "expected_output": entry.get("extra_output") or _guess_expected_output(extra_code),
            "walkthrough": _walkthrough_from_code(extra_code, title),
        },
    ]
    for idx, custom in enumerate(entry.get("examples") or [], start=1):
        if isinstance(custom, dict) and custom.get("code"):
            examples.append(
                {
                    "title": custom.get("title") or f"Exemple complémentaire {idx} — {title}",
                    "code": custom["code"],
                    "commentary": custom.get("commentary")
                    or f"Variante pédagogique pour « {title} ».",
                    "expected_output": custom.get("expected_output")
                    or _guess_expected_output(custom["code"]),
                    "walkthrough": custom.get("walkthrough")
                    or _walkthrough_from_code(custom["code"], title),
                }
            )

    content = lesson(
        introduction=entry["intro"],
        analogy=entry["analogy"],
        definitions=definitions,
        explanation=entry["explanation"],
        examples=examples,
        line_by_line=lines,
        common_errors=(entry.get("errors") or [])
        + [
            f"Confondre {title} avec une notion voisine du même module.",
            "Savoir réciter sans pouvoir corriger un petit programme.",
        ],
        best_practices=(entry.get("practices") or [])
        + [
            "Fais le quiz de leçon juste après la lecture.",
            "Demande au professeur IA de t'interroger à l'oral.",
        ],
        summary=[
            entry["definition"],
            f"Retiens l'analogie et l'exemple de {title}.",
            "Enchaîne avec l'exercice et le quiz de la leçon.",
        ],
        guided_exercise={
            "title": "Exercice guidé",
            "statement": (
                f"Reproduis l'exemple de « {title} », change une valeur, "
                "exécute, puis explique l'effet observé."
            ),
        },
        autonomous_exercise={
            "title": "Exercice autonome",
            "statement": (
                f"Invente un mini exemple original qui utilise « {title} » "
                "sans recopier le cours."
            ),
        },
        checkpoint_question=entry.get("question")
        or f"Explique {title} avec tes propres mots et donne un exemple.",
        exam_tips=exam_tips,
    )
    return enrich_examples_content(content, title, source=source)


def build_generated_content(title: str, module_title: str, module_order: int) -> dict:
    kb_entry = kb_lookup(title)
    if kb_entry:
        return build_from_knowledge_base(title, module_title, module_order, kb_entry)

    topic = _match_topic(title)
    focus = topic["focus"] if topic else f"la notion « {title} »"
    sample = topic["code"] if topic else (
        "void main() {\n"
        f"  print('Étudier: {title}');\n"
        "}\n"
    )
    question = topic["question"] if topic else f"Explique {title} avec tes propres mots et donne un exemple."

    raw = lesson(
        introduction=(
            f"Dans cette leçon du module « {module_title} », tu vas comprendre {focus}. "
            "On part d'une idée simple, puis on passe à un exemple concret utilisable à l'examen."
        ),
        analogy=(
            f"Pense à {title} comme une brique de ton futur projet Flutter : "
            "si la brique est claire, tout l'édifice devient plus solide."
        ),
        definitions=[
            {
                "term": title,
                "definition": (
                    f"«{title}» est une compétence clé de {module_title}. "
                    "Tu dois savoir la définir, la reconnaître dans un code, et l'appliquer."
                ),
            }
        ],
        explanation=(
            f"Pour maîtriser {title}, suis cette méthode :\n"
            "1. Comprends le rôle de la notion.\n"
            "2. Observe un exemple minimal.\n"
            "3. Modifie une valeur et prédis le résultat.\n"
            "4. Réécris l'exemple sans regarder.\n"
            "Cette boucle te prépare efficacement à l'examen Flutter."
        ),
        examples=[
            {
                "title": f"Exemple de référence — {title}",
                "code": sample,
                "commentary": f"Exemple de départ pour travailler « {title} ». Modifie-le dans le Code Lab.",
                "walkthrough": _walkthrough_from_code(sample, title),
            }
        ],
        line_by_line=_walkthrough_from_code(sample, title),
        common_errors=[
            f"Réciter {title} sans savoir l'appliquer.",
            "Copier un exemple sans prédire le résultat.",
            "Mélanger cette notion avec une notion voisine du même module.",
        ],
        best_practices=[
            "Explique la notion à voix haute en 30 secondes.",
            "Écris un exemple minimal de mémoire.",
            "Demande au professeur IA de t'interroger ensuite.",
        ],
        summary=[
            f"Tu as travaillé {title} dans {module_title}.",
            "Tu as un exemple de référence.",
            "Prochaine étape : exercice puis question de validation.",
        ],
        guided_exercise={
            "title": "Exercice guidé",
            "statement": f"Reproduis l'exemple de {title}, change une valeur, puis explique l'effet.",
        },
        autonomous_exercise={
            "title": "Exercice autonome",
            "statement": f"Crée un mini exemple original qui utilise {title} sans recopier le cours.",
        },
        checkpoint_question=question,
        exam_tips=[
            f"Module {module_order} : priorise la compréhension active, pas la mémorisation passive.",
        ],
    )
    return enrich_examples_content(raw, title)


def get_lesson_content(module_order: int, title: str, module_title: str) -> dict:
    """Préfère les packs enrichis, puis convertit en cours narratif (style Jour 2)."""
    kb_entry = kb_lookup(title)
    pack_rich = bool(
        kb_entry
        and kb_entry.get("intro")
        and kb_entry.get("code")
        and (kb_entry.get("extra_code") or kb_entry.get("definitions") or kb_entry.get("lines"))
    )
    if pack_rich:
        legacy = build_from_knowledge_base(title, module_title, module_order, kb_entry)
    else:
        key = (module_order, title)
        if key in PRIORITY_CONTENT:
            content = PRIORITY_CONTENT[key]
            if kb_entry and kb_entry.get("source"):
                tips = list(content.get("exam_tips") or [])
                tip = f"Référence officielle : {kb_entry['source']}"
                if tip not in tips:
                    tips.append(tip)
                    content = {**content, "exam_tips": tips}
            legacy = enrich_examples_content(
                content,
                title,
                source=(kb_entry or {}).get("source", ""),
            )
        else:
            legacy = build_generated_content(title, module_title, module_order)

    return build_narrative(
        title=title,
        module_title=module_title,
        module_order=module_order,
        entry=kb_entry if pack_rich else None,
        legacy=legacy,
    )
