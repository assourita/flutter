"""
Catalogue pédagogique Flutter Learning Studio.

Les leçons prioritaires pour l'examen ont un contenu rédigé à la main.
Les autres leçons sont enrichies via knowledge_base (dart.dev / docs.flutter.dev),
avec un fallback structuré si le titre n'est pas encore indexé.
"""

from __future__ import annotations

from courses.knowledge_base import lookup as kb_lookup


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


def build_from_knowledge_base(title: str, module_title: str, module_order: int, entry: dict) -> dict:
    """Construit une leçon complète à partir d'une entrée knowledge_base enrichie (docs officielles)."""
    source = entry.get("source", "")
    lines = [{"line": line, "explanation": expl} for line, expl in entry.get("lines", [])]
    if not lines:
        lines = [
            {"line": "point d'entrée / widget", "explanation": "Démarre l'exemple."},
            {"line": "notion clé", "explanation": f"Illustre {title}."},
        ]

    exam_tips = [
        f"Module {module_order} — {module_title} : sois capable d'expliquer {title} à l'oral.",
        "Cite un exemple minimal et prédits son résultat.",
    ]
    if source:
        exam_tips.append(f"Référence officielle : {source}")

    extra_example = {
        "title": "Variante d'entraînement examen",
        "code": (
            entry.get("extra_code")
            or (
                "void main() {\n"
                f"  // Variante: applique {title} avec d'autres valeurs\n"
                f"  print('Entraînement: {title}');\n"
                "}\n"
            )
        ),
        "commentary": (
            f"Change les valeurs, prédits le résultat, puis vérifie dans le Code Lab. "
            f"Objectif: être capable d'expliquer {title} à l'oral en 45 secondes."
        ),
    }

    definitions = list(entry.get("definitions") or [])
    if not definitions:
        definitions = [{"term": title, "definition": entry["definition"]}]
    if not any(d.get("term") == "Application examen" for d in definitions):
        definitions.append(
            {
                "term": "Application examen",
                "definition": (
                    f"À l'écrit/oral : définir « {title} », illustrer, "
                    "prédire un résultat et repérer une erreur typique."
                ),
            }
        )

    examples = [
        {
            "title": "Exemple issu des notions officielles",
            "code": entry["code"],
            "commentary": (
                f"Exemple de référence pour {title}. "
                + (f"Inspiré de {source}." if source else "À exécuter dans le Code Lab.")
            ),
        },
        extra_example,
    ]
    for idx, custom in enumerate(entry.get("examples") or [], start=1):
        if isinstance(custom, dict) and custom.get("code"):
            examples.append(
                {
                    "title": custom.get("title") or f"Exemple complémentaire {idx}",
                    "code": custom["code"],
                    "commentary": custom.get("commentary")
                    or f"Variante pédagogique pour {title}.",
                }
            )

    return lesson(
        introduction=entry["intro"],
        analogy=entry["analogy"],
        definitions=definitions,
        explanation=(
            f"{entry['explanation']}\n\n"
            f"Approfondissement — {title}\n"
            f"1. Lis la définition à voix haute.\n"
            f"2. Relie l'analogie à un cas concret de ton projet Flutter.\n"
            f"3. Reproduis le code, modifie une valeur, prédits le résultat.\n"
            f"4. Réponds au checkpoint sans notes, puis vérifie avec le quiz de leçon.\n"
            f"5. Fais l'exercice noté en bas de page si disponible."
        ),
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
            "Checklist oral: définir → illustrer → prédire → corriger une erreur.",
            "Enchaîne avec les exercices et questions en bas de leçon.",
        ],
        guided_exercise={
            "title": "Exercice guidé",
            "statement": (
                f"Reproduis l'exemple de « {title} », change une valeur, "
                "exécute, puis explique l'effet observé. "
                "Si un exercice noté est disponible en bas de page, ouvre-le ensuite."
            ),
        },
        autonomous_exercise={
            "title": "Exercice autonome",
            "statement": (
                f"Invente un mini exemple original qui utilise « {title} » "
                "dans un contexte d'examen (sans recopier le cours). "
                "Puis réponds aux questions du quiz de leçon."
            ),
        },
        checkpoint_question=entry.get("question")
        or f"Explique {title} avec tes propres mots et donne un exemple.",
        exam_tips=exam_tips
        + [
            "En bas de chaque leçon: exercices notés + questions interactives.",
            "Répète jusqu'à 80%+ sur le quiz de leçon avant de passer au module suivant.",
        ],
    )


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

    return lesson(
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
                "title": "Exemple de référence",
                "code": sample,
                "commentary": f"Exemple de départ pour travailler {title}. Modifie-le dans le Code Lab.",
            }
        ],
        line_by_line=[
            {"line": "void main() / widget racine", "explanation": "Point d'entrée ou point de composition."},
            {"line": "instruction principale", "explanation": f"Met en œuvre {title}."},
            {"line": "affichage / retour", "explanation": "Rend le résultat observable."},
        ],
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


def get_lesson_content(module_order: int, title: str, module_title: str) -> dict:
    """Préfère les packs enrichis module-par-module quand disponibles."""
    kb_entry = kb_lookup(title)
    # Les packs module_packs priment dès qu'une entrée réelle existe.
    pack_rich = bool(
        kb_entry
        and kb_entry.get("intro")
        and kb_entry.get("code")
        and (kb_entry.get("extra_code") or kb_entry.get("definitions") or kb_entry.get("lines"))
    )
    if pack_rich:
        return build_from_knowledge_base(title, module_title, module_order, kb_entry)

    key = (module_order, title)
    if key in PRIORITY_CONTENT:
        content = PRIORITY_CONTENT[key]
        if kb_entry and kb_entry.get("source"):
            tips = list(content.get("exam_tips") or [])
            tip = f"Référence officielle : {kb_entry['source']}"
            if tip not in tips:
                tips.append(tip)
                content = {**content, "exam_tips": tips}
        return content
    return build_generated_content(title, module_title, module_order)
