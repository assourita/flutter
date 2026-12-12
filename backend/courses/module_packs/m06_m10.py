"""
Contenu pédagogique enrichi — modules 6 à 10 (POO, Dart avancé, Flutter, widgets, layout).
Sources : dart.dev, docs.flutter.dev, api.flutter.dev.
"""

from __future__ import annotations


def _lesson(
    *,
    intro: str,
    analogy: str,
    definition: str,
    explanation: str,
    code: str,
    extra_code: str,
    lines: list[tuple[str, str]],
    errors: list[str],
    practices: list[str],
    question: str,
    source: str,
    definitions: list[dict[str, str]] | None = None,
) -> dict:
    entry: dict = {
        "intro": intro,
        "analogy": analogy,
        "definition": definition,
        "explanation": explanation,
        "code": code,
        "extra_code": extra_code,
        "lines": lines,
        "errors": errors,
        "practices": practices,
        "question": question,
        "source": source,
    }
    if definitions is not None:
        entry["definitions"] = definitions
    return entry


ENRICHED: dict[str, dict] = {
    # ─── Module 6 : Programmation orientée objet ───────────────────────────
    "Classes et objets": _lesson(
        intro=(
            "En Dart, presque tout est un objet. Une classe décrit la forme commune d'une famille "
            "d'objets (champs + comportements) ; chaque instance créée avec `new` ou l'appel du "
            "constructeur est un objet distinct en mémoire. C'est le cœur de la POO à l'examen."
        ),
        analogy=(
            "La classe « FicheÉlève » est le formulaire vierge ; chaque élève rempli est un objet "
            "avec les mêmes rubriques mais des valeurs différentes."
        ),
        definition="Classe = modèle (blueprint) ; objet = instance concrète de cette classe.",
        definitions=[
            {"term": "Classe", "definition": "Déclaration regroupant état (champs) et comportements (méthodes)."},
            {"term": "Objet / instance", "definition": "Entité créée à partir d'une classe, avec son propre état."},
            {"term": "Object", "definition": "Super-classe implicite de presque tous les types Dart."},
        ],
        explanation=(
            "Selon dart.dev/language/classes, tu déclares `class Student { ... }`, puis tu instancies "
            "`final s = Student('Awa');`. Chaque objet possède ses propres valeurs de champs. "
            "À l'examen, on te demandera souvent de distinguer « je définis un type » (classe) "
            "de « j'en crée un exemplaire » (objet), et d'expliquer pourquoi deux instances "
            "de la même classe sont indépendantes (ex. deux Student avec des noms différents)."
        ),
        code=(
            "class Student {\n"
            "  String name;\n"
            "  int age;\n"
            "  Student(this.name, this.age);\n"
            "  void introduce() => print('Je suis $name, $age ans');\n"
            "}\n\n"
            "void main() {\n"
            "  final a = Student('Awa', 20);\n"
            "  final b = Student('Moussa', 22);\n"
            "  a.introduce();\n"
            "  b.introduce();\n"
            "}\n"
        ),
        extra_code=(
            "class Counter {\n"
            "  int value = 0;\n"
            "  void tick() => value++;\n"
            "}\n\n"
            "void main() {\n"
            "  final c1 = Counter();\n"
            "  final c2 = Counter();\n"
            "  c1.tick();\n"
            "  print(c1.value); // 1\n"
            "  print(c2.value); // 0 — instances séparées\n"
            "}\n"
        ),
        lines=[
            ("class Student", "Déclare un nouveau type réutilisable."),
            ("Student(this.name, this.age);", "Constructeur raccourci : initialise les champs."),
            ("final a = Student('Awa', 20);", "Crée une instance (objet) sur le tas."),
            ("a.introduce();", "Appelle une méthode sur cet objet précis."),
        ],
        errors=[
            "Confondre la classe (le type) avec une variable qui contient une instance.",
            "Oublier le constructeur et laisser des champs non-nullables non initialisés.",
            "Modifier un champ via la classe au lieu d'une instance (Student.name = ...).",
            "Croire que deux variables pointent toujours vers le même objet sans le vouloir.",
        ],
        practices=[
            "Nomme les classes en PascalCase (Student, BankAccount).",
            "Une classe = un concept métier clair (responsabilité unique).",
            "Illustre toujours avec au moins deux instances pour montrer l'indépendance.",
            "Référence dart.dev/language/classes pour les détails du constructeur.",
        ],
        question="Quelle est la différence entre une classe et un objet ? Donne un exemple en Dart.",
        source="https://dart.dev/language/classes",
    ),
    "Attributs et propriétés": _lesson(
        intro=(
            "Les attributs (champs, fields) stockent l'état d'un objet : nom, solde, liste d'items. "
            "En Dart null-safe, chaque champ non-nullable doit être initialisé avant lecture. "
            "L'examen teste ta capacité à déclarer, lire et modifier cet état correctement."
        ),
        analogy="Sur une carte d'identité : chaque ligne (nom, date) est un attribut de la personne.",
        definition="Attribut = variable d'instance attachée à chaque objet de la classe.",
        definitions=[
            {"term": "Field / champ", "definition": "Donnée stockée dans l'objet."},
            {"term": "Instance variable", "definition": "Attribut propre à chaque instance, pas partagé par la classe."},
            {"term": "late", "definition": "Retarde l'initialisation obligatoire à la première assignation."},
        ],
        explanation=(
            "Tu accèdes aux attributs avec la notation pointée : `student.name`. Les champs peuvent "
            "être `final` (référence non réassignable) ou mutables. La doc officielle rappelle que "
            "les champs non déclarés `static` existent par objet. Pour l'examen, maîtrise "
            "`String name;`, `final int id;`, et l'initialisation via constructeur `this.name`."
        ),
        code=(
            "class Book {\n"
            "  final String title;\n"
            "  int pages;\n"
            "  Book(this.title, this.pages);\n"
            "}\n\n"
            "void main() {\n"
            "  final b = Book('Dart en 24h', 320);\n"
            "  print(b.title);\n"
            "  b.pages = 340;\n"
            "  print(b.pages);\n"
            "}\n"
        ),
        extra_code=(
            "class Sensor {\n"
            "  late double calibration;\n"
            "  void start() {\n"
            "    calibration = 1.0;\n"
            "  }\n"
            "}\n"
        ),
        lines=[
            ("final String title;", "Attribut immuable après construction."),
            ("int pages;", "Attribut modifiable sur l'instance."),
            ("Book(this.title, this.pages);", "Initialise les champs à la création."),
            ("b.pages = 340;", "Mutation de l'état de l'objet b uniquement."),
        ],
        errors=[
            "Lire un champ non-nullable avant initialisation (erreur compile).",
            "Exposer tous les champs publics sans encapsulation quand l'invariant doit être protégé.",
            "Confondre attribut d'instance et variable `static` partagée.",
            "Oublier que `final` sur un champ interdit la réassignation, pas la mutation d'un objet mutable.",
        ],
        practices=[
            "Marque `final` ce qui ne doit jamais être réassigné après construction.",
            "Initialise via constructeur plutôt que dans des méthodes dispersées.",
            "Utilise `late` seulement avec une stratégie claire d'assignation avant lecture.",
            "Nomme les champs en camelCase, noms nominaux (age, balance).",
        ],
        question="Comment lit-on et modifie-t-on un attribut nommé `pages` sur un objet `Book` ?",
        source="https://dart.dev/language/classes",
    ),
    "Méthodes": _lesson(
        intro=(
            "Une méthode est une fonction déclarée dans une classe. Elle opère sur l'état de l'instance "
            "(incrémenter, valider, formater) ou fournit un comportement `static` au niveau du type. "
            "C'est le « verbe » de ton objet à l'examen POO."
        ),
        analogy="Un distributeur de tickets : appuyer sur « suivant » (méthode) fait avancer le compteur interne.",
        definition="Méthode = fonction membre appelée sur une instance (ou `ClassName.method` si static).",
        definitions=[
            {"term": "Méthode d'instance", "definition": "Requiert un objet ; accède implicitement à `this`."},
            {"term": "Méthode static", "definition": "Attachée à la classe, sans instance obligatoire."},
            {"term": "Override", "definition": "Redéfinition d'une méthode héritée avec `@override`."},
        ],
        explanation=(
            "Dart permet `void deposit(double amount) { _balance += amount; }`. L'appel se fait via "
            "`account.deposit(50);`. Les méthodes peuvent être synchrone, async, ou factory. "
            "À l'écrit, vérifie la signature (paramètres, type de retour) et si l'appel utilise "
            "le bon objet. Compare avec une fonction top-level : la méthode vit dans la classe."
        ),
        code=(
            "class Counter {\n"
            "  int value = 0;\n"
            "  void increment() => value++;\n"
            "  int read() => value;\n"
            "}\n\n"
            "void main() {\n"
            "  final c = Counter();\n"
            "  c.increment();\n"
            "  print(c.read());\n"
            "}\n"
        ),
        extra_code=(
            "class MathUtil {\n"
            "  static int sum(int a, int b) => a + b;\n"
            "}\n\n"
            "void main() {\n"
            "  print(MathUtil.sum(3, 4));\n"
            "}\n"
        ),
        lines=[
            ("void increment()", "Méthode d'instance sans valeur de retour."),
            ("value++", "Mutate l'attribut de l'objet courant."),
            ("c.increment();", "Appel sur l'instance c."),
            ("static int sum", "Méthode de classe, pas besoin d'objet."),
        ],
        errors=[
            "Appeler une méthode d'instance sans créer d'objet au préalable.",
            "Oublier `return` quand le type de retour n'est pas void.",
            "Confondre paramètres formels et arguments à l'appel.",
            "Méthode trop longue mélangeant UI et logique métier (en Flutter).",
        ],
        practices=[
            "Verbes pour les méthodes : `increment`, `validate`, `toJson`.",
            "Garde les méthodes courtes et testables.",
            "Utilise `static` pour utilitaires sans état d'instance.",
            "Annote `@override` quand tu redéfinis une méthode parente.",
        ],
        question="Quelle différence entre une fonction top-level et une méthode d'instance ?",
        source="https://dart.dev/language/classes",
    ),
    "Constructeurs": _lesson(
        intro=(
            "Le constructeur prépare un objet neuf : il initialise les champs obligatoires et peut "
            "exécuter des vérifications. Dart offre la syntaxe raccourcie `Point(this.x, this.y)` "
            "très fréquente à l'examen."
        ),
        analogy="Mise en service d'une voiture neuve : chaque pièce reçoit sa valeur initiale avant départ.",
        definition="Constructeur = méthode spéciale portant le nom de la classe, invoquée à la création.",
        definitions=[
            {"term": "Constructeur par défaut", "definition": "Généré si aucun constructeur explicite (tous champs optionnels/null)."},
            {"term": "Initialising formal", "definition": "Paramètre `this.field` dans la liste du constructeur."},
            {"term": "Initialiser list", "definition": "`: expr` après les paramètres pour chaîner l'initialisation."},
        ],
        explanation=(
            "Exemple officiel : `class Point { double x, y; Point(this.x, this.y); }`. "
            "L'appel `Point(3, 4)` alloue l'objet et assigne x et y. Si un champ est non-nullable, "
            "le constructeur doit le garantir initialisé avant la fin de la construction. "
            "L'examen peut te demander de compléter un constructeur manquant."
        ),
        code=(
            "class Point {\n"
            "  final double x;\n"
            "  final double y;\n"
            "  Point(this.x, this.y);\n"
            "}\n\n"
            "void main() {\n"
            "  final p = Point(3, 4);\n"
            "  print('${p.x}, ${p.y}');\n"
            "}\n"
        ),
        extra_code=(
            "class User {\n"
            "  final String name;\n"
            "  final int level;\n"
            "  User(this.name, [this.level = 1]);\n"
            "}\n\n"
            "void main() {\n"
            "  print(User('Awa').level);\n"
            "}\n"
        ),
        lines=[
            ("Point(this.x, this.y);", "Raccourci : paramètres → champs."),
            ("final double x;", "Champ qui ne sera plus réassigné."),
            ("Point(3, 4)", "Expression de création = appel du constructeur."),
            ("[this.level = 1]", "Paramètre optionnel avec valeur par défaut."),
        ],
        errors=[
            "Champs non-nullables non initialisés dans le constructeur.",
            "Mauvais ordre ou type des arguments à l'appel.",
            "Oublier que `const` constructeur a des règles strictes (compile-time).",
            "Logique lourde dans le constructeur (préfère factory ou méthodes).",
        ],
        practices=[
            "Initialise tout champ requis dans le constructeur principal.",
            "Utilise `final` sur les champs immuables après construction.",
            "Paramètres nommés pour les API avec beaucoup d'options (voir leçon suivante).",
            "Relis l'exemple Spacecraft sur dart.dev comme modèle d'examen.",
        ],
        question="À quoi sert un constructeur et comment écrit-on `Student(this.name)` ?",
        source="https://dart.dev/language/classes",
    ),
    "Constructeurs nommés": _lesson(
        intro=(
            "Les constructeurs nommés offrent plusieurs chemins de création pour une même classe, "
            "par ex. `User.guest()`, `User.fromJson(Map)`. C'est un pattern officiel documenté sur dart.dev."
        ),
        analogy="Plusieurs portes d'entrée dans un bâtiment : accueil visiteurs, livraisons, personnel.",
        definition="Constructeur secondaire syntaxique : `ClassName.identifier(...)`.",
        definitions=[
            {"term": "Named constructor", "definition": "Constructeur avec un nom après le point."},
            {"term": "Redirecting constructor", "definition": "`: this(...)` délègue à un autre constructeur."},
            {"term": "Factory constructor", "definition": "Peut renvoyer une instance existante ; mot-clé `factory`."},
        ],
        explanation=(
            "Tu écris `User.guest() : name = 'Invité';` ou tu rediriges `User.admin(String n) : this(n, role: 'admin');`. "
            "Les named constructors clarifient l'intention à la lecture du code. "
            "À l'examen, distingue bien named constructor (syntaxe `Class.name`) et factory "
            "(peut retourner du cache ou un sous-type)."
        ),
        code=(
            "class User {\n"
            "  String name;\n"
            "  String role;\n"
            "  User(this.name, {this.role = 'member'});\n"
            "  User.guest() : name = 'Invité', role = 'guest';\n"
            "  User.admin(String name) : this(name, role: 'admin');\n"
            "}\n\n"
            "void main() {\n"
            "  print(User.guest().role);\n"
            "  print(User.admin('Awa').role);\n"
            "}\n"
        ),
        extra_code=(
            "class Point {\n"
            "  double x, y;\n"
            "  Point(this.x, this.y);\n"
            "  Point.origin() : x = 0, y = 0;\n"
            "}\n"
        ),
        lines=[
            ("User.guest()", "Constructeur nommé sans paramètres."),
            (": name = 'Invité'", "Liste d'initialisation des champs."),
            ("User.admin(String name) : this(name, ...)", "Redirection vers constructeur principal."),
            ("{this.role = 'member'}", "Paramètre nommé optionnel dans le constructeur."),
        ],
        errors=[
            "Oublier d'initialiser tous les champs non-nullables dans un named constructor.",
            "Confondre `factory User.fromJson` et `User.fromJson` simple.",
            "Chaîner mal `this(...)` avec des arguments invalides.",
            "Multiplier les constructeurs sans sens métier (lisibilité).",
        ],
        practices=[
            "Noms parlants : `fromJson`, `empty`, `origin`, `guest`.",
            "Délègue au constructeur principal via `: this(...)`.",
            "Documente quel named constructor utiliser dans chaque cas.",
            "Étudie l'exemple Spacecraft de la doc Dart.",
        ],
        question="Donne un cas d'usage de constructeur nommé et sa syntaxe.",
        source="https://dart.dev/language/classes",
    ),
    "Encapsulation": _lesson(
        intro=(
            "L'encapsulation protège les invariants (solde jamais négatif, email valide) en contrôlant "
            "qui peut lire ou modifier les données internes. En Dart, la privacy est à l'échelle de la "
            "bibliothèque (fichier), pas de la classe."
        ),
        analogy="Le capot de la voiture : tu accélères sans toucher chaque boulon du moteur.",
        definition="Encapsulation = masquer les détails internes et exposer une API publique contrôlée.",
        definitions=[
            {"term": "_private", "definition": "Identifiant préfixé par `_` : visible seulement dans la même library."},
            {"term": "Invariant", "definition": "Règle métier que l'objet doit toujours respecter."},
            {"term": "API publique", "definition": "Méthodes/getters accessibles aux consommateurs du type."},
        ],
        explanation=(
            "Champ `double _balance = 0;` + méthodes `deposit` / getter `balance`. "
            "Les consommateurs ne peuvent pas faire `_balance = -100` depuis un autre fichier. "
            "Attention examen : `_` ≠ private Java par classe ; deux classes du même fichier partagent l'accès."
        ),
        code=(
            "class BankAccount {\n"
            "  double _balance = 0;\n"
            "  void deposit(double amount) {\n"
            "    if (amount <= 0) return;\n"
            "    _balance += amount;\n"
            "  }\n"
            "  double get balance => _balance;\n"
            "}\n\n"
            "void main() {\n"
            "  final acc = BankAccount();\n"
            "  acc.deposit(50);\n"
            "  print(acc.balance);\n"
            "}\n"
        ),
        extra_code=(
            "// Dans un autre fichier, acc.balance OK mais acc._balance est interdit.\n"
        ),
        lines=[
            ("double _balance", "Champ privé à la bibliothèque courante."),
            ("if (amount <= 0) return;", "Valide avant de muter l'état."),
            ("get balance => _balance;", "Exposition en lecture seule contrôlée."),
            ("acc.deposit(50);", "Seule API autorisée pour créditer."),
        ],
        errors=[
            "Tout laisser public et espérer que personne ne casse l'invariant.",
            "Croire que `_` rend invisible à l'intérieur du même fichier library.",
            "Exposer un champ mutable alors qu'un getter suffit.",
            "Validation absente dans les méthodes publiques de mutation.",
        ],
        practices=[
            "Commence par masquer les champs, expose des méthodes métier.",
            "Valide les entrées dans les setters et méthodes.",
            "Organise le code par feature/library pour que `_` ait du sens.",
            "Teste qu'on ne peut pas violer l'invariant depuis l'extérieur.",
        ],
        question="Que signifie un identifiant commençant par `_` en Dart ?",
        source="https://dart.dev/language/classes",
    ),
    "Getters et setters": _lesson(
        intro=(
            "Getters et setters te permettent d'accéder aux données comme à des propriétés tout en "
            "contrôlant le calcul ou la validation. Ils sont essentiels pour les valeurs dérivées "
            "(prix TTC, nom complet) et l'encapsulation fine."
        ),
        analogy="Une vitrine (getter) montre le prix ; le caissier (setter) vérifie avant de changer l'étiquette.",
        definition="`get` lit une propriété ; `set` écrit avec contrôle optionnel.",
        definitions=[
            {"term": "Getter", "definition": "Méthode sans parenthèses obligatoires, simule un champ en lecture."},
            {"term": "Setter", "definition": "Méthode `set name(value)` appelée à l'assignation."},
            {"term": "Propriété calculée", "definition": "Getter qui dérive la valeur sans stockage dédié."},
        ],
        explanation=(
            "Exemple : `double get fahrenheit => celsius * 1.8 + 32;`. "
            "Tu peux écrire `temp.fahrenheit` sans parenthèses. Les setters valident : "
            "`set age(int v) { if (v >= 0) _age = v; }`. "
            "À l'examen, on peut te demander d'ajouter un getter pour éviter un champ redondant."
        ),
        code=(
            "class Temperature {\n"
            "  double celsius = 0;\n"
            "  double get fahrenheit => celsius * 1.8 + 32;\n"
            "  set fahrenheit(double f) => celsius = (f - 32) / 1.8;\n"
            "}\n\n"
            "void main() {\n"
            "  final t = Temperature()..celsius = 100;\n"
            "  print(t.fahrenheit);\n"
            "}\n"
        ),
        extra_code=(
            "class Rectangle {\n"
            "  double width, height;\n"
            "  Rectangle(this.width, this.height);\n"
            "  double get area => width * height;\n"
            "}\n"
        ),
        lines=[
            ("get fahrenheit", "Propriété calculée à la lecture."),
            ("set fahrenheit", "Conversion inverse à l'écriture."),
            ("..celsius = 100", "Cascade : configure puis lit fahrenheit."),
            ("get area", "Évite de stocker une valeur redondante."),
        ],
        errors=[
            "Getter avec effets de bord lourds (I/O, setState implicite).",
            "Setter sans validation alors que l'invariant l'exige.",
            "Oublier que getters/setters peuvent être async (rare) mal utilisés.",
            "Créer getter + champ public dupliquant la même info.",
        ],
        practices=[
            "Getters rapides, purs si possible.",
            "Place la validation dans les setters.",
            "Préfère getter à un champ si la valeur se déduit.",
            "Utilise `@override` sur getter/setter redéfinis.",
        ],
        question="Pourquoi utiliser un getter plutôt qu'un champ public pour `area` ?",
        source="https://dart.dev/language/classes",
    ),
    "Héritage": _lesson(
        intro=(
            "L'héritage modélise une relation « est-un » : un `Dog` est un `Animal`. "
            "La classe fille récupère champs et méthodes du parent et peut en ajouter ou en redéfinir. "
            "Dart n'autorise qu'une seule superclasse via `extends`."
        ),
        analogy="Un enfant hérite des traits génétiques du parent et développe ses propres talents.",
        definition="Héritage = transmission des caractéristiques d'une classe à une sous-classe.",
        definitions=[
            {"term": "Superclasse", "definition": "Classe parente étendue."},
            {"term": "Sous-classe", "definition": "Classe qui extends une autre."},
            {"term": "Is-a", "definition": "Relation sémantique : Student is-a Person."},
        ],
        explanation=(
            "Tu factorises le code commun dans `Animal`, puis `class Dog extends Animal`. "
            "Le polymorphisme permet de traiter un `Dog` comme `Animal`. "
            "L'examen vérifie que tu n'hérites pas pour du simple partage de code sans relation logique "
            "(préférer composition ou mixin si ce n'est pas un is-a)."
        ),
        code=(
            "class Animal {\n"
            "  void breathe() => print('respire');\n"
            "}\n\n"
            "class Dog extends Animal {\n"
            "  void bark() => print('wouf');\n"
            "}\n\n"
            "void main() {\n"
            "  final d = Dog();\n"
            "  d.breathe();\n"
            "  d.bark();\n"
            "}\n"
        ),
        extra_code=(
            "void feed(Animal a) => print('nourrit ${a.runtimeType}');\n\n"
            "void main() {\n"
            "  feed(Dog());\n"
            "}\n"
        ),
        lines=[
            ("class Dog extends Animal", "Dog hérite de Animal."),
            ("d.breathe();", "Méthode héritée utilisable sur Dog."),
            ("void bark()", "Comportement spécifique à Dog."),
            ("feed(Dog())", "Dog substituable là où Animal est attendu."),
        ],
        errors=[
            "Hériter sans relation is-a réelle (mauvais modèle).",
            "Hiérarchies trop profondes difficiles à maintenir.",
            "Oublier de chaîner le constructeur parent si nécessaire.",
            "Confondre héritage d'implémentation et contrat (implements).",
        ],
        practices=[
            "Préfère composition quand la relation n'est pas is-a.",
            "Garde une profondeur d'héritage raisonnable.",
            "Documente pourquoi extends est le bon choix.",
            "Combine avec `@override` pour les redéfinitions.",
        ],
        question="Combien de superclasses une classe Dart peut-elle étendre avec extends ?",
        source="https://dart.dev/language/extend",
    ),
    "extends": _lesson(
        intro=(
            "Le mot-clé `extends` déclare explicitement qu'une classe dérive d'une autre. "
            "C'est la syntaxe obligatoire pour l'héritage simple en Dart."
        ),
        analogy="Brancher une rallonge spécialisée sur une multiprise de base.",
        definition="`extends` = héritage de classe ; la sous-classe obtient les membres non privés du parent.",
        definitions=[
            {"term": "extends", "definition": "Mot-clé d'héritage simple en Dart."},
            {"term": "Member inheritance", "definition": "Champs et méthodes (hors _) deviennent utilisables."},
            {"term": "Subtype", "definition": "Dog est un sous-type de Animal si Dog extends Animal."},
        ],
        explanation=(
            "Exemple doc : `class Orbiter extends Spacecraft { ... }`. "
            "La sous-classe peut appeler `super` pour atteindre le parent. "
            "Question classique à l'examen : compléter `class Student extends Person { ... }` "
            "avec un constructeur `Student(super.name);` (super parameters)."
        ),
        code=(
            "class Person {\n"
            "  String name;\n"
            "  Person(this.name);\n"
            "  void greet() => print('Bonjour $name');\n"
            "}\n\n"
            "class Student extends Person {\n"
            "  Student(super.name);\n"
            "  void study() => print('$name révise Flutter');\n"
            "}\n\n"
            "void main() {\n"
            "  Student('Awa').greet();\n"
            "}\n"
        ),
        extra_code=(
            "class A {\n"
            "  void show() => print('A');\n"
            "}\n"
            "class B extends A {\n"
            "  @override\n"
            "  void show() => print('B');\n"
            "}\n"
        ),
        lines=[
            ("extends Person", "Student est une sous-classe de Person."),
            ("Student(super.name);", "Passe name au constructeur parent."),
            ("Student('Awa').greet();", "Méthode héritée appelée sur Student."),
            ("@override void show()", "Redéfinition explicite."),
        ],
        errors=[
            "Utiliser extends avec plusieurs parents (interdit).",
            "Oublier super dans le constructeur quand le parent n'a pas de défaut.",
            "Étendre une classe `final` (impossible).",
            "Étendre alors qu'implements suffirait pour un contrat pur.",
        ],
        practices=[
            "Vérifie la relation is-a avant extends.",
            "Utilise super parameters pour alléger les constructeurs.",
            "Annote les overrides.",
            "Lis dart.dev/language/extend pour les règles récentes.",
        ],
        question="Que fait le mot-clé extends ?",
        source="https://dart.dev/language/extend",
    ),
    "super": _lesson(
        intro=(
            "`super` référence la classe parente : constructeur `super.name`, appel de méthode "
            "`super.greet()`, lecture `super.field`. Indispensable pour étendre sans dupliquer."
        ),
        analogy="Demander au parent « fais déjà la partie commune » avant d'ajouter ta couche.",
        definition="`super` = accès aux membres et constructeurs de la superclasse.",
        definitions=[
            {"term": "super()", "definition": "Appel du constructeur parent dans la liste d'initialisation."},
            {"term": "super.method()", "definition": "Invocation de la version parente d'une méthode."},
            {"term": "Super parameter", "definition": "Paramètre constructeur `super.x` (Dart 2.17+)."},
        ],
        explanation=(
            "Dans un `@override void hello() { super.hello(); print('plus'); }`, "
            "tu enrichis le comportement parent. En constructeur : "
            "`Child(int a) : super(a * 2);`. L'examen peut montrer un override incomplet "
            "où tu dois ajouter super pour conserver la logique de base."
        ),
        code=(
            "class Logger {\n"
            "  void log(String msg) => print('[LOG] $msg');\n"
            "}\n\n"
            "class AuditLogger extends Logger {\n"
            "  @override\n"
            "  void log(String msg) {\n"
            "    super.log('AUDIT: $msg');\n"
            "  }\n"
            "}\n\n"
            "void main() {\n"
            "  AuditLogger().log('login');\n"
            "}\n"
        ),
        extra_code=(
            "class Base {\n"
            "  int value;\n"
            "  Base(this.value);\n"
            "}\n"
            "class Derived extends Base {\n"
            "  Derived(int v) : super(v + 1);\n"
            "}\n"
        ),
        lines=[
            ("super.log('AUDIT:", "Réutilise la logique du parent."),
            ("@override", "Signale une redéfinition intentionnelle."),
            ("Derived(int v) : super(v + 1)", "Chaîne le constructeur parent."),
            ("AuditLogger().log(", "Comportement combiné parent + enfant."),
        ],
        errors=[
            "Appeler super hors contexte d'héritage.",
            "Oublier super() dans un constructeur si le parent n'a pas de défaut.",
            "super après le corps du constructeur (liste d'init uniquement).",
            "Récursion infinie en override sans super bien placé.",
        ],
        practices=[
            "Appelle super quand tu étends, pas seulement quand tu remplaces.",
            "Utilise super parameters pour clarifier.",
            "Teste que le comportement parent est conservé.",
            "Lis les messages d'erreur sur les constructeurs chaînés.",
        ],
        question="À quoi sert `super.method()` dans un override ?",
        source="https://dart.dev/language/extend",
    ),
    "Polymorphisme": _lesson(
        intro=(
            "Le polymorphisme permet de manipuler plusieurs types concrets via une interface commune "
            "(superclasse ou contrat). Le même appel `shape.area()` donne des résultats différents "
            "selon Circle ou Square."
        ),
        analogy="Dire « démarre ! » à une voiture ou à une moto : même ordre, moteurs différents.",
        definition="Polymorphisme = une référence de type parent peut pointer vers des sous-types.",
        definitions=[
            {"term": "Substitution", "definition": "Un sous-type peut remplacer son super-type."},
            {"term": "Liaison dynamique", "definition": "La méthode appelée dépend du type réel de l'objet."},
            {"term": "Type statique", "definition": "Type déclaré de la variable (ex. Shape)."},
        ],
        explanation=(
            "`List<Shape> shapes = [Circle(2), Square(3)];` puis boucle `s.area()`. "
            "Pas besoin de if/else sur le type si chaque classe implémente correctement. "
            "À l'examen : explique pourquoi `Animal a = Dog();` est valide et ce que fait `a.speak()` "
            "si speak est override dans Dog."
        ),
        code=(
            "abstract class Shape {\n"
            "  double area();\n"
            "}\n\n"
            "class Circle implements Shape {\n"
            "  final double r;\n"
            "  Circle(this.r);\n"
            "  @override\n"
            "  double area() => 3.14 * r * r;\n"
            "}\n\n"
            "class Square implements Shape {\n"
            "  final double side;\n"
            "  Square(this.side);\n"
            "  @override\n"
            "  double area() => side * side;\n"
            "}\n\n"
            "void main() {\n"
            "  final shapes = <Shape>[Circle(2), Square(3)];\n"
            "  for (final s in shapes) {\n"
            "    print(s.area());\n"
            "  }\n"
            "}\n"
        ),
        extra_code=(
            "class Animal {\n"
            "  void speak() => print('...');\n"
            "}\n"
            "class Cat extends Animal {\n"
            "  @override\n"
            "  void speak() => print('miaou');\n"
            "}\n"
        ),
        lines=[
            ("abstract class Shape", "Contrat commun area()."),
            ("List<Shape>", "Liste polymorphique."),
            ("s.area()", "Dispatch selon le type réel."),
            ("@override double area()", "Implémentation concrète par classe."),
        ],
        errors=[
            "Casts brutaux `as Dog` au lieu du polymorphisme propre.",
            "Oublier override → bugs silencieux ou warnings.",
            "Confondre surcharge et redéfinition.",
            "Liste typée trop restrictive empêchant le polymorphisme.",
        ],
        practices=[
            "Programme vers le type parent ou l'interface.",
            "Utilise des méthodes override cohérentes.",
            "Évite les instanceof/casts inutiles.",
            "Illustre avec une boucle sur une collection de base.",
        ],
        question="Donne un exemple simple de polymorphisme en Dart.",
        source="https://dart.dev/language/classes",
    ),
    "Classes abstraites": _lesson(
        intro=(
            "Une classe abstraite sert de squelette : certaines méthodes n'ont pas d'implémentation "
            "et doivent être fournies par les sous-classes. On ne peut pas instancier directement "
            "`Animal()` si Animal est abstract."
        ),
        analogy="Plan de maison incomplet : les finitions obligatoires sont à charge des constructeurs.",
        definition="`abstract class` : instanciation interdite ; peut mêler méthodes concrètes et abstraites.",
        definitions=[
            {"term": "Méthode abstraite", "definition": "Déclarée sans corps ; doit être implémentée."},
            {"term": "abstract class", "definition": "Classe non instanciable directement."},
            {"term": "Template method", "definition": "Méthode concrète qui appelle des hooks abstraits."},
        ],
        explanation=(
            "`abstract class Animal { void speak(); void breathe() { print('ok'); } }`. "
            "La sous-classe `extends Animal` doit implémenter `speak`. "
            "Différence examen : abstract class peut avoir du code partagé ; "
            "interface pure via implements impose tout le contrat sans héritage d'implémentation."
        ),
        code=(
            "abstract class Animal {\n"
            "  String name;\n"
            "  Animal(this.name);\n"
            "  void speak();\n"
            "  void introduce() => print('Je suis $name');\n"
            "}\n\n"
            "class Dog extends Animal {\n"
            "  Dog(super.name);\n"
            "  @override\n"
            "  void speak() => print('wouf');\n"
            "}\n\n"
            "void main() {\n"
            "  final d = Dog('Rex');\n"
            "  d.introduce();\n"
            "  d.speak();\n"
            "}\n"
        ),
        extra_code=(
            "// Animal a = Animal('x'); // Erreur de compilation\n"
        ),
        lines=[
            ("abstract class Animal", "Non instanciable."),
            ("void speak();", "Méthode abstraite sans corps."),
            ("void introduce()", "Méthode concrète héritée."),
            ("Dog extends Animal", "Doit implémenter speak."),
        ],
        errors=[
            "Instancier une classe abstract directement.",
            "Oublier d'implémenter une méthode abstraite dans l'enfant.",
            "Mettre abstract sur une classe sans méthode abstraite (parfois inutile).",
            "Confondre abstract class et interface.",
        ],
        practices=[
            "Utilise abstract pour factoriser du code + imposer des hooks.",
            "Garde les méthodes abstraites minimales.",
            "Documente le contrat attendu des sous-classes.",
            "Préfère interface si aucun code partagé.",
        ],
        question="Peut-on écrire `Animal()` si Animal est abstract ? Pourquoi ?",
        source="https://dart.dev/language/classes",
    ),
    "Interfaces": _lesson(
        intro=(
            "En Dart, toute classe définit une interface implicite. `implements` force une classe "
            "à fournir toutes les API publiques d'un autre type, sans héritage d'implémentation."
        ),
        analogy="Cahier des charges : plusieurs équipes livrent le même plan de fonctionnalités.",
        definition="`implements` = contrat strict ; tu réécris chaque membre requis.",
        definitions=[
            {"term": "implements", "definition": "Déclaration de conformité à une interface."},
            {"term": "Contrat", "definition": "Ensemble de signatures à respecter."},
            {"term": "Mock", "definition": "Implémentation de test d'une interface métier."},
        ],
        explanation=(
            "`class ConsoleLogger implements Logger { @override void log(String m) => print(m); }`. "
            "Tu peux implements plusieurs classes (contrairement à extends). "
            "Examen : extends partage l'implémentation ; implements ne récupère pas le corps des méthodes."
        ),
        code=(
            "abstract class PaymentGateway {\n"
            "  Future<bool> charge(double amount);\n"
            "}\n\n"
            "class FakeGateway implements PaymentGateway {\n"
            "  @override\n"
            "  Future<bool> charge(double amount) async {\n"
            "    return amount > 0;\n"
            "  }\n"
            "}\n\n"
            "Future<void> main() async {\n"
            "  final gw = FakeGateway();\n"
            "  print(await gw.charge(10));\n"
            "}\n"
        ),
        extra_code=(
            "class Service {}\n"
            "class MockService implements Service {\n"
            "  // Doit réimplémenter tous les membres publics de Service.\n"
            "}\n"
        ),
        lines=[
            ("implements PaymentGateway", "Contrat de charge."),
            ("Future<bool> charge", "Signature imposée."),
            ("@override", "Implémentation explicite."),
            ("FakeGateway()", "Substitution dans les tests."),
        ],
        errors=[
            "Oublier un membre requis → erreur de compilation.",
            "Confondre extends (héritage) et implements (contrat).",
            "implements plusieurs types sans override clair.",
            "Appeler super sur implements (pas d'implémentation héritée).",
        ],
        practices=[
            "implements pour mocks et adaptateurs.",
            "extends quand tu veux réutiliser le code parent.",
            "Documente les interfaces métier stables.",
            "Teste avec une fausse implémentation (Fake).",
        ],
        question="Quelle différence entre extends et implements ?",
        source="https://dart.dev/language/extend",
    ),
    "Mixins": _lesson(
        intro=(
            "Les mixins ajoutent des capacités réutilisables à plusieurs classes sans héritage multiple. "
            "Syntaxe : `mixin Piloted { ... }` puis `class Craft extends Spacecraft with Piloted`."
        ),
        analogy="Modules de compétence plug-and-play : « sait logger », « sait piloter », branchables sur des classes différentes.",
        definition="Mixin = bloc de code injecté avec `with` ; résout l'héritage multiple limité de Dart.",
        definitions=[
            {"term": "mixin", "definition": "Déclaration réutilisable de méthodes/champs."},
            {"term": "with", "definition": "Applique un ou plusieurs mixins à une classe."},
            {"term": "on", "definition": "Restreint un mixin à certaines superclasses (`mixin X on Y`)."},
        ],
        explanation=(
            "Exemple officiel Piloted / Spacecraft. L'ordre des `with` compte pour la résolution de méthodes. "
            "À l'examen : mixin ≠ extends ; utilise-le pour comportements transverses (logging, parsing) "
            "partagés entre classes sans lien is-a."
        ),
        code=(
            "mixin Logger {\n"
            "  void log(String msg) => print('[LOG] $msg');\n"
            "}\n\n"
            "class ApiClient with Logger {\n"
            "  void fetch() {\n"
            "    log('GET /users');\n"
            "  }\n"
            "}\n\n"
            "void main() {\n"
            "  ApiClient().fetch();\n"
            "}\n"
        ),
        extra_code=(
            "mixin Piloted {\n"
            "  int pilots = 0;\n"
            "  void addPilot(String name) => pilots++;\n"
            "}\n"
            "class Spacecraft {\n"
            "  String name;\n"
            "  Spacecraft(this.name);\n"
            "}\n"
            "class PilotedCraft extends Spacecraft with Piloted {\n"
            "  PilotedCraft(super.name);\n"
            "}\n"
        ),
        lines=[
            ("mixin Logger", "Déclare le bloc réutilisable."),
            ("class ApiClient with Logger", "Injecte les méthodes du mixin."),
            ("log('GET /users')", "Méthode disponible sur ApiClient."),
            ("extends Spacecraft with Piloted", "Combine héritage + mixin."),
        ],
        errors=[
            "Abuser des mixins pour de la logique métier couplée.",
            "Ordre `with` incorrect en cas de conflit de méthodes.",
            "Oublier `on` quand le mixin dépend d'une superclasse.",
            "Confondre mixin et classe utilitaire static.",
        ],
        practices=[
            "Mixins focalisés et nommés clairement.",
            "Préfère composition si une seule classe en a besoin.",
            "Étudie l'exemple Spacecraft de dart.dev.",
            "Limite le nombre de mixins par classe.",
        ],
        question="Comment ajoute-t-on un mixin à une classe ?",
        source="https://dart.dev/language/mixins",
    ),
    # ─── Module 7 : Concepts avancés de Dart ───────────────────────────────────
    "Null safety": _lesson(
        intro=(
            "Depuis Dart 2.12, le null safety est intégré au type system : par défaut, une variable "
            "ne peut pas être null. Cela réduit les NullPointerException à l'exécution et force "
            "à traiter explicitement l'absence de valeur."
        ),
        analogy="Une boîte fermée et étiquetée « obligatoire » vs une boîte « peut être vide ».",
        definition="Null safety = types non-nullables par défaut ; suffixe ? pour nullabilité.",
        definitions=[
            {"term": "Non-nullable", "definition": "Type T qui n'accepte jamais null."},
            {"term": "Nullable", "definition": "Type T? qui accepte null ou une valeur T."},
            {"term": "Sound null safety", "definition": "Garanties vérifiées statiquement par l'analyseur."},
        ],
        explanation=(
            "`String name` ne peut pas recevoir null. `String? nickname` peut rester null jusqu'à assignation. "
            "L'analyzer signale les accès dangereux. Migration : dart.dev/null-safety. "
            "À l'examen, explique pourquoi null safety rend le code plus sûr et cite ?. , ??, !."
        ),
        code=(
            "void main() {\n"
            "  String title = 'Flutter';\n"
            "  String? subtitle;\n"
            "  print(title);\n"
            "  print(subtitle ?? '(sans sous-titre)');\n"
            "}\n"
        ),
        extra_code=(
            "// String? s = title; // OK (promotion contextuelle possible)\n"
            "// String t = subtitle; // Erreur : nullable → non-nullable\n"
        ),
        lines=[
            ("String title", "Non-nullable : doit avoir une String."),
            ("String? subtitle", "Nullable : peut être null."),
            ("subtitle ?? '(sans sous-titre)'", "Affichage sûr avec valeur par défaut."),
            ("print(title)", "Pas de vérification null requise."),
        ],
        errors=[
            "Assigner null à un type non-nullable.",
            "Ignorer les avertissements de l'analyzer.",
            "Abuser de ! pour faire taire le compilateur.",
            "Croire que dynamic contourne les règles sans risque.",
        ],
        practices=[
            "Préfère les types non-nullables quand la valeur existe toujours.",
            "Utilise ?. et ?? avant !.",
            "Active l'analyzer strict en projet.",
            "Lis https://dart.dev/null-safety pour la migration.",
        ],
        question="Que signifie le ? après un type comme String? ?",
        source="https://dart.dev/null-safety",
    ),
    "Types nullable": _lesson(
        intro=(
            "Un type nullable `T?` est l'union de `T` et `null`. C'est la façon explicite de modéliser "
            "une donnée optionnelle : surnom, réponse API absente, champ formulaire vide."
        ),
        analogy="Champ « deuxième prénom » sur un formulaire : souvent vide, parfois rempli.",
        definition="T? accepte null ; valeur par défaut d'un champ nullable non initialisé = null.",
        definitions=[
            {"term": "T?", "definition": "Syntaxe nullable équivalente à T | null."},
            {"term": "Initialisation tardive", "definition": "late T sans ? si assigné avant lecture."},
            {"term": "Required", "definition": "Paramètre nommé qui ne peut pas être omis."},
        ],
        explanation=(
            "Déclaration `String? middleName;` → vaut null tant qu'on n'assigne pas. "
            "Avant d'utiliser comme String, tu dois promouvoir, tester, ou coalescer. "
            "Question examen : différence entre `String? s` non initialisé et `String s = ''`."
        ),
        code=(
            "void main() {\n"
            "  String? city;\n"
            "  print(city == null);\n"
            "  city = 'Bamako';\n"
            "  print(city);\n"
            "}\n"
        ),
        extra_code=(
            "void greet(String? name) {\n"
            "  final label = name ?? 'Invité';\n"
            "  print('Bonjour $label');\n"
            "}\n"
        ),
        lines=[
            ("String? city;", "Nullable, initialisé implicitement à null."),
            ("city == null", "Test d'absence."),
            ("city = 'Bamako'", "Assignation valide String dans T?."),
            ("name ?? 'Invité'", "Repli si null."),
        ],
        errors=[
            "Appeler .length sur nullable sans ?. ou test.",
            "Oublier ? sur le type quand null est possible.",
            "Confondre '' (vide) et null (absence).",
            "Utiliser late? sans stratégie d'assignation.",
        ],
        practices=[
            "Nullable seulement si l'absence a un sens métier.",
            "Documente pourquoi un champ est nullable.",
            "Normalise null vs chaîne vide selon les règles API.",
            "Teste les branches null dans les quiz.",
        ],
        question="Que vaut une String? non initialisée ?",
        source="https://dart.dev/language/variables",
    ),
    "Opérateur ?.": _lesson(
        intro=(
            "L'opérateur d'accès conditionnel `?.` invoque une méthode ou lit une propriété "
            "uniquement si le récepteur n'est pas null ; sinon l'expression entière vaut null."
        ),
        analogy="Tu ne ouvres le tiroir que s'il existe ; sinon tu n'insistes pas.",
        definition="`expr?.member` : null-safe access ; résultat nullable si membre renvoie une valeur.",
        definitions=[
            {"term": "?.", "definition": "Navigation conditionnelle sur nullable."},
            {"term": "?[]", "definition": "Accès index nullable sur liste/map nullable."},
            {"term": "Short-circuit", "definition": "Arrêt dès que le récepteur est null."},
        ],
        explanation=(
            "`user?.profile?.avatarUrl` chaîne des accès sans cascade d'if. "
            "Type du résultat peut être String? si avatarUrl est String. "
            "Examen : prédire `name?.toUpperCase()` quand name est null → null, pas d'exception."
        ),
        code=(
            "class Profile {\n"
            "  String? bio;\n"
            "  Profile(this.bio);\n"
            "}\n\n"
            "void main() {\n"
            "  Profile? p;\n"
            "  print(p?.bio?.toUpperCase());\n"
            "  p = Profile('dev Flutter');\n"
            "  print(p.bio?.length);\n"
            "}\n"
        ),
        extra_code=(
            "void main() {\n"
            "  List<int>? nums;\n"
            "  print(nums?.length);\n"
            "  nums = [1, 2];\n"
            "  print(nums?.first);\n"
            "}\n"
        ),
        lines=[
            ("Profile? p;", "Objet potentiellement absent."),
            ("p?.bio", "Si p null → null, sinon bio."),
            ("bio?.toUpperCase()", "Chaînage safe sur bio nullable."),
            ("nums?.length", "Accès safe à une liste nullable."),
        ],
        errors=[
            "Utiliser . au lieu de ?. sur nullable.",
            "Oublier que le résultat reste nullable.",
            "Chaîner trop sans ?? final pour l'UI.",
            "Confondre ?. avec ?.call() sur Function?.",
        ],
        practices=[
            "Combine ?. avec ?? pour l'affichage.",
            "Évite ! si ?. suffit.",
            "Lis le type inféré de l'expression.",
            "Pratique sur profils utilisateur optionnels.",
        ],
        question="Que renvoie name?.length si name est null ?",
        source="https://dart.dev/language/operators",
    ),
    "Opérateur !": _lesson(
        intro=(
            "L'opérateur `!` (null assertion) dit au compilateur : « je garantis que cette valeur "
            "n'est pas null maintenant ». Si tu te trompes, tu obtiens une exception à l'exécution."
        ),
        analogy="Tu jures que la boîte contient quelque chose ; si elle est vide, tout casse.",
        definition="`expr!` : cast non-null affiché ; lève si expr est null.",
        definitions=[
            {"term": "!", "definition": "Null assertion operator."},
            {"term": "Promotion", "definition": "Affiner le type après if (x != null)."},
            {"term": "TypeError", "definition": "Exception si ! sur null réel."},
        ],
        explanation=(
            "Préfère la promotion : `if (name != null) { print(name.length); }`. "
            "Utilise ! en dernier recours quand tu as déjà vérifié ailleurs. "
            "Examen classique : `String? s; print(s!.length);` → crash."
        ),
        code=(
            "void main() {\n"
            "  String? code = 'OK';\n"
            "  print(code!.length);\n"
            "  code = null;\n"
            "  // print(code!.length); // Exception en runtime\n"
            "}\n"
        ),
        extra_code=(
            "void main() {\n"
            "  String? name;\n"
            "  if (name != null) {\n"
            "    print(name.length); // promotion, pas besoin de !\n"
            "  }\n"
            "}\n"
        ),
        lines=[
            ("String? code = 'OK'", "Nullable avec valeur."),
            ("code!.length", "Assertion : traité comme String."),
            ("if (name != null)", "Promotion de type dans le bloc."),
            ("// code!.length sur null", "Provoque une exception."),
        ],
        errors=[
            "Mettre ! partout pour faire taire l'analyzer.",
            "! après une expression réellement null.",
            "! après await sans re-vérifier mounted/null.",
            "Ignorer les alternatives ?? et ?.",
        ],
        practices=[
            "Promotion if/switch pattern d'abord.",
            "! seulement avec preuve métier forte.",
            "En Flutter, vérifie context après async.",
            "Tests unitaires sur branches null.",
        ],
        question="Que se passe-t-il si tu exécutes null! ?",
        source="https://dart.dev/language/operators",
    ),
    "Opérateur ??": _lesson(
        intro=(
            "L'opérateur de coalescence nulle `??` renvoie l'opérande de gauche si elle n'est pas null, "
            "sinon l'opérande de droite. Idéal pour valeurs par défaut à l'affichage et la config."
        ),
        analogy="Plan B si plan A est indisponible.",
        definition="`a ?? b` : si a != null → a, sinon b.",
        definitions=[
            {"term": "??", "definition": "Null-coalescing operator."},
            {"term": "??=", "definition": "Assigne b seulement si la variable est null."},
            {"term": "Default", "definition": "Valeur de repli côté droit."},
        ],
        explanation=(
            "`city ?? 'Inconnue'`, `timeout ?? const Duration(seconds: 30)`. "
            "Le côté droit est évalué paresseusement seulement si gauche est null. "
            "Ne confonds pas avec `||` (booléens). Examen : prédire `null ?? 5` → 5."
        ),
        code=(
            "void main() {\n"
            "  String? nickname;\n"
            "  final display = nickname ?? 'Anonyme';\n"
            "  print(display);\n"
            "  int? score;\n"
            "  score ??= 0;\n"
            "  print(score);\n"
            "}\n"
        ),
        extra_code=(
            "void main() {\n"
            "  print(null ?? 'défaut');\n"
            "  print('Awa' ?? 'défaut');\n"
            "}\n"
        ),
        lines=[
            ("nickname ?? 'Anonyme'", "Affichage avec repli."),
            ("final display", "Type inféré String ici."),
            ("score ??= 0", "Assigne 0 seulement si score était null."),
            ("'Awa' ?? 'défaut'", "Gauche non null → 'Awa'."),
        ],
        errors=[
            "Confondre ?? avec opérateur logique ||.",
            "Mettre une expression coûteuse à droite sans nécessité.",
            "Chaîne mal typée (int ?? String sans cast).",
            "Oublier que ?? ne convertit pas, seulement choisit.",
        ],
        practices=[
            "Très utile pour Text() et labels UI.",
            "Combine avec ?. : user?.name ?? 'Invité'.",
            "??= pour initialisation paresseuse.",
            "Tests avec null et non-null.",
        ],
        question="Que fait l'opérateur ?? ?",
        source="https://dart.dev/language/operators",
    ),
    "Exceptions": _lesson(
        intro=(
            "Une exception interrompt le flux normal quand une erreur survient : parsing invalide, "
            "division par zéro, réseau coupé. Dart utilise des objets Error/Exception levés par throw."
        ),
        analogy="L'alarme incendie : tout le monde arrête l'activité normale pour gérer l'urgence.",
        definition="Exception = objet signalant un échec ; levée avec throw, capturée avec catch.",
        definitions=[
            {"term": "throw", "definition": "Lève une exception (objet ou primitive)."},
            {"term": "Exception", "definition": "Type de base pour erreurs récupérables."},
            {"term": "Error", "definition": "Souvent bugs logiciels ; à ne pas attraper naïvement."},
        ],
        explanation=(
            "`throw FormatException('invalide');` crée et lance. Tu peux throw n'importe quel objet, "
            "mais préfère des types expressifs. "
            "À l'examen : différence entre erreur anticipée (validation) et exception après coup."
        ),
        code=(
            "double parsePositive(String raw) {\n"
            "  final v = double.tryParse(raw);\n"
            "  if (v == null || v < 0) {\n"
            "    throw FormatException('Nombre positif attendu: $raw');\n"
            "  }\n"
            "  return v;\n"
            "}\n\n"
            "void main() {\n"
            "  try {\n"
            "    print(parsePositive('12.5'));\n"
            "    print(parsePositive('abc'));\n"
            "  } catch (e) {\n"
            "    print('Erreur: $e');\n"
            "  }\n"
            "}\n"
        ),
        extra_code=(
            "void validateAge(int age) {\n"
            "  if (age < 0) throw ArgumentError('age négatif');\n"
            "}\n"
        ),
        lines=[
            ("throw FormatException", "Interrompt et remonte la pile."),
            ("double.tryParse", "Évite exception si non numérique."),
            ("catch (e)", "Capture l'objet lancé."),
            ("ArgumentError", "Type d'erreur pour argument invalide."),
        ],
        errors=[
            "throw silencieux sans message utile.",
            "Attraper Object ou tout sans rethrow quand nécessaire.",
            "Utiliser exceptions pour flux normal (préfère if).",
            "Confondre Exception et erreurs async non attrapées.",
        ],
        practices=[
            "Messages clairs en français pour l'utilisateur final.",
            "Types d'exception spécifiques.",
            "Valide avant throw quand possible (tryParse).",
            "Journalise côté serveur, message simple côté UI.",
        ],
        question="Quel mot-clé lève une exception ?",
        source="https://dart.dev/language/error-handling",
    ),
    "try/catch/finally": _lesson(
        intro=(
            "try entoure le code risqué ; catch réagit à une exception ; finally s'exécute toujours "
            "(souvent pour libérer des ressources). Syntaxe : on Type catch (e, s) pour filtrer."
        ),
        analogy="Essayer un saut, être rattrapé par le filet, puis ranger le matériel.",
        definition="Structure try/catch/finally et clauses on pour capture typée.",
        definitions=[
            {"term": "try", "definition": "Bloc surveillé."},
            {"term": "on", "definition": "Filtre le type d'exception attrapée."},
            {"term": "finally", "definition": "Bloc exécuté dans tous les cas (sauf kill)."},
        ],
        explanation=(
            "`on FormatException catch (e) { ... } catch (e, st) { ... } finally { cleanup(); }`. "
            "finally tourne même si return dans try/catch. "
            "Examen : finally s'exécute-t-il si try réussit ? Oui."
        ),
        code=(
            "void main() {\n"
            "  try {\n"
            "    final n = int.parse('42');\n"
            "    print('OK $n');\n"
            "  } on FormatException catch (e) {\n"
            "    print('Format: $e');\n"
            "  } catch (e) {\n"
            "    print('Autre: $e');\n"
            "  } finally {\n"
            "    print('Nettoyage');\n"
            "  }\n"
            "}\n"
        ),
        extra_code=(
            "int risky() {\n"
            "  try {\n"
            "    return int.parse('x');\n"
            "  } catch (_) {\n"
            "    return -1;\n"
            "  } finally {\n"
            "    print('finally');\n"
            "  }\n"
            "}\n"
        ),
        lines=[
            ("try {", "Zone à risque."),
            ("on FormatException", "Capture ciblée."),
            ("catch (e)", "Capture générique ensuite."),
            ("finally { print('Nettoyage')", "Toujours exécuté."),
        ],
        errors=[
            "catch vide qui avale les bugs.",
            "Logique métier lourde dans finally.",
            "Oublier rethrow après logging.",
            "Plusieurs catch mal ordonnés (générique avant spécifique).",
        ],
        practices=[
            "on Type pour exceptions attendues.",
            "finally pour fermer fichiers/streams.",
            "Log + message utilisateur distincts.",
            "Préfère tryParse quand l'échec est fréquent.",
        ],
        question="finally s'exécute-t-il si try se termine sans erreur ?",
        source="https://dart.dev/language/error-handling",
    ),
    "Futures": _lesson(
        intro=(
            "Un Future<T> représente une valeur ou une erreur disponible plus tard : requête HTTP, "
            "lecture fichier, Timer. C'est la brique de l'asynchrone avant async/await."
        ),
        analogy="Ticket de resto : tu n'as pas encore le plat, mais une promesse de le recevoir.",
        definition="Future<T> = résultat différé ; complété par valeur T ou erreur.",
        definitions=[
            {"term": "Future", "definition": "Objet représentant un résultat asynchrone."},
            {"term": "Completer", "definition": "Manuellement compléter un Future."},
            {"term": "then", "definition": "Chaîne de callbacks sur Future (avant await)."},
        ],
        explanation=(
            "`Future<String> fetch() => Future.delayed(Duration(seconds:1), () => 'data');`. "
            "await suspend sans bloquer le thread UI. "
            "Examen : Future<String> vs String ; une fonction async retourne toujours Future."
        ),
        code=(
            "Future<String> loadConfig() {\n"
            "  return Future.delayed(\n"
            "    const Duration(milliseconds: 300),\n"
            "    () => 'production',\n"
            "  );\n"
            "}\n\n"
            "Future<void> main() async {\n"
            "  final env = await loadConfig();\n"
            "  print(env);\n"
            "}\n"
        ),
        extra_code=(
            "Future<int> fail() => Future.error('réseau');\n\n"
            "Future<void> main() async {\n"
            "  try {\n"
            "    await fail();\n"
            "  } catch (e) {\n"
            "    print(e);\n"
            "  }\n"
            "}\n"
        ),
        lines=[
            ("Future.delayed", "Simule une tâche asynchrone."),
            ("Future<String> loadConfig", "Type de retour explicite."),
            ("await loadConfig()", "Attend la complétion."),
            ("Future.error", "Future terminé par une erreur."),
        ],
        errors=[
            "Oublier await → tu manipules le Future, pas la valeur.",
            "Ignorer les erreurs non attrapées (unhandled).",
            "Bloquer l'UI avec du travail synchrone lourd.",
            "Confondre Future et Stream.",
        ],
        practices=[
            "Type Future<T> explicite sur les APIs.",
            "try/catch autour des await critiques.",
            "Utilise Future.microtask pour enchaîner proprement.",
            "FutureBuilder en Flutter pour lier à l'UI.",
        ],
        question="Que représente Future<String> ?",
        source="https://dart.dev/language/async",
    ),
    "async et await": _lesson(
        intro=(
            "async marque une fonction qui peut suspendre via await. await attend la fin d'un Future "
            "sans bloquer physiquement le isolate — le code après await s'exécute au résultat."
        ),
        analogy="Commander au restaurant : tu attends ton plat tout en laissant le serveur travailler ailleurs.",
        definition="async → fonction retournant Future ; await → pause jusqu'au Future complété.",
        definitions=[
            {"term": "async", "definition": "Mot-clé sur fonction/méthode asynchrone."},
            {"term": "await", "definition": "Utilisable seulement dans corps async."},
            {"term": "Future<void>", "definition": "Async sans valeur utile mais avec complétion."},
        ],
        explanation=(
            "`Future<void> main() async { final d = await fetch(); }`. "
            "await propage les erreurs comme un throw synchrone (dans try/catch). "
            "Examen : pourquoi await exige async ? Parce que await transforme le flux en Future."
        ),
        code=(
            "Future<int> sumAsync(int a, int b) async {\n"
            "  await Future.delayed(const Duration(milliseconds: 100));\n"
            "  return a + b;\n"
            "}\n\n"
            "Future<void> main() async {\n"
            "  final result = await sumAsync(2, 3);\n"
            "  print(result);\n"
            "}\n"
        ),
        extra_code=(
            "Future<void> loadAll() async {\n"
            "  final results = await Future.wait([\n"
            "    sumAsync(1, 2),\n"
            "    sumAsync(3, 4),\n"
            "  ]);\n"
            "  print(results);\n"
            "}\n"
        ),
        lines=[
            ("async {", "Corps peut contenir await."),
            ("await Future.delayed", "Pause simulée."),
            ("return a + b", "Enveloppé implicitement en Future<int>."),
            ("Future.wait", "Parallélise plusieurs Futures."),
        ],
        errors=[
            "await hors fonction async (syntax error).",
            "Oublier async sur main dans scripts Dart.",
            "Utiliser context Flutter après await sans mounted.",
            "await dans une boucle séquentielle alors que parallel suffit.",
        ],
        practices=[
            "try/catch autour des chaînes await réseau.",
            "Vérifie mounted en StatefulWidget après await.",
            "Future.wait pour indépendants.",
            "Nomme les fonctions async clairement (load*, fetch*).",
        ],
        question="Pourquoi await doit-il être dans une fonction async ?",
        source="https://dart.dev/language/async",
    ),
    "Streams": _lesson(
        intro=(
            "Un Stream<T> émet zéro ou plusieurs valeurs dans le temps (événements, chunks, capteurs). "
            "Contrairement à Future (une valeur), Stream = séquence asynchrone."
        ),
        analogy="Robinet : l'eau coule en plusieurs fois, pas en un seul verre.",
        definition="Stream<T> = flux asynchrone d'événements T, potentiellement infini.",
        definitions=[
            {"term": "async*", "definition": "Fonction génératrice de Stream."},
            {"term": "yield", "definition": "Émet une valeur dans un async*."},
            {"term": "await for", "definition": "Consomme un Stream séquentiellement."},
        ],
        explanation=(
            "Création : `Stream<int> counter() async* { for (var i=1;i<=3;i++) yield i; }`. "
            "Consommation : `await for (final n in counter()) { print(n); }`. "
            "Flutter : StreamBuilder lie un Stream à l'UI."
        ),
        code=(
            "Stream<int> ticks() async* {\n"
            "  for (var i = 1; i <= 3; i++) {\n"
            "    await Future.delayed(const Duration(milliseconds: 50));\n"
            "    yield i;\n"
            "  }\n"
            "}\n\n"
            "Future<void> main() async {\n"
            "  await for (final t in ticks()) {\n"
            "    print('tick $t');\n"
            "  }\n"
            "}\n"
        ),
        extra_code=(
            "final ctrl = StreamController<int>();\n"
            "ctrl.stream.listen((v) => print(v));\n"
            "ctrl.add(10);\n"
            "await ctrl.close();\n"
        ),
        lines=[
            ("async*", "Déclare un générateur de Stream."),
            ("yield i", "Pousse une valeur aux abonnés."),
            ("await for", "Lit chaque événement à son arrivée."),
            ("StreamController", "Stream manuel pour tests/events."),
        ],
        errors=[
            "Confondre Future et Stream à l'examen.",
            "Oublier de fermer/annuler une subscription.",
            "Écouter deux fois un single-subscription stream.",
            "Pas gérer onError sur listen.",
        ],
        practices=[
            "await for pour consommation simple.",
            "StreamBuilder en Flutter.",
            "Annule subscription dans dispose.",
            "Documente broadcast vs single.",
        ],
        question="Quelle différence entre Future et Stream ?",
        source="https://dart.dev/language/async",
    ),
    "Gestion des erreurs": _lesson(
        intro=(
            "Gérer les erreurs, c'est combiner validation préventive, try/catch, messages utilisateur "
            "clairs et reprise (retry). En Flutter : états loading/error/data, SnackBar, log."
        ),
        analogy="Filets sous le trapèze + protocole si quelqu'un tombe.",
        definition="Stratégie globale : anticiper, capturer, informer, récupérer.",
        definitions=[
            {"term": "tryParse", "definition": "Alternative sans exception pour parsing."},
            {"term": "Result pattern", "definition": "Retourner succès/échec sans throw."},
            {"term": "Zone", "definition": "runZonedGuarded capture erreurs non attrapées."},
        ],
        explanation=(
            "Entrée utilisateur : `int.tryParse` plutôt que parse. Réseau : try/catch + message. "
            "Évite d'afficher la stack trace à l'utilisateur final. "
            "Examen : cite deux techniques pour éviter un crash sur saisie invalide."
        ),
        code=(
            "int safeScore(String input) {\n"
            "  final parsed = int.tryParse(input);\n"
            "  if (parsed == null) return 0;\n"
            "  if (parsed < 0 || parsed > 20) return 0;\n"
            "  return parsed;\n"
            "}\n\n"
            "void main() {\n"
            "  print(safeScore('14'));\n"
            "  print(safeScore('abc'));\n"
            "}\n"
        ),
        extra_code=(
            "Future<String> fetchLabel() async {\n"
            "  try {\n"
            "  return await Future.value('OK');\n"
            "  } catch (_) {\n"
            "    return 'Erreur de chargement';\n"
            "  }\n"
            "}\n"
        ),
        lines=[
            ("int.tryParse", "Pas d'exception si invalide."),
            ("if (parsed == null) return 0", "Garde-fou métier."),
            ("parsed < 0 || parsed > 20", "Valide la plage."),
            ("catch (_) { return 'Erreur", "Message utilisateur safe."),
        ],
        errors=[
            "Laisser l'app planter sur entrée vide.",
            "Montrer FormatException brute dans l'UI.",
            "catch sans action (retry/log).",
            "Mélanger erreur technique et message pédagogique.",
        ],
        practices=[
            "Valide tôt, affiche tard.",
            "États UI explicites : chargement / erreur / succès.",
            "Journalise pour le développeur, simplifie pour l'élève.",
            "Tests sur entrées limites (null, '', 'x').",
        ],
        question="Cite 2 techniques pour éviter un crash sur entrée utilisateur.",
        source="https://dart.dev/language/error-handling",
    ),
    # ─── Module 8 : Découverte de Flutter ──────────────────────────────────────
    "Architecture Flutter": _lesson(
        intro=(
            "Flutter empile trois couches : framework Dart (widgets), moteur C++ (Skia/Impeller), "
            "embedder plateforme. Tu écris surtout dans la couche widgets ; le moteur peint pixels."
        ),
        analogy="Pièce de théâtre : script Dart, metteur en scène moteur, scène = écran natif.",
        definition="Architecture déclarative : UI = arbre de widgets recomposé à chaque changement d'état.",
        definitions=[
            {"term": "Framework", "definition": "Bibliothèque widgets/Material/Cupertino en Dart."},
            {"term": "Engine", "definition": "Rendu, I/O bas niveau, compilation AOT/JIT."},
            {"term": "Embedder", "definition": "Pont vers Android/iOS/web/desktop."},
        ],
        explanation=(
            "docs.flutter.dev : tu décris l'interface avec des widgets immuables ; Flutter calcule "
            "le diff et met à jour le rendu. Pas de bridge JSON vers composants natifs pour chaque widget. "
            "À l'examen : cite runApp, widget tree, et le rôle du moteur de rendu."
        ),
        code=(
            "import 'package:flutter/material.dart';\n\n"
            "void main() {\n"
            "  runApp(const MyApp());\n"
            "}\n\n"
            "class MyApp extends StatelessWidget {\n"
            "  const MyApp({super.key});\n"
            "  @override\n"
            "  Widget build(BuildContext context) {\n"
            "    return MaterialApp(\n"
            "      home: Scaffold(body: Center(child: Text('Architecture'))),\n"
            "    );\n"
            "  }\n"
            "}\n"
        ),
        extra_code=(
            "// Couche app (Dart) → Engine → Plateforme\n"
            "// Hot reload recharge le code Dart, pas le moteur entier.\n"
        ),
        lines=[
            ("runApp(const MyApp())", "Attache la racine UI."),
            ("StatelessWidget", "Widget sans état interne mutable."),
            ("build(BuildContext context)", "Fabrique le sous-arbre."),
            ("MaterialApp", "Couche Material au-dessus du moteur."),
        ],
        errors=[
            "Penser que Flutter « wrappe » uniquement des widgets natifs.",
            "Mettre toute la logique dans main sans widgets.",
            "Confondre moteur et framework.",
            "Ignorer la recomposition (rebuild) lors des changements.",
        ],
        practices=[
            "Compose de petits widgets nommés.",
            "Sépare UI et logique progressivement.",
            "Lis docs.flutter.dev/resources/architectural-overview.",
            "Teste hot reload pour voir le cycle.",
        ],
        question="Que démarre runApp dans l'architecture Flutter ?",
        source="https://docs.flutter.dev/resources/architectural-overview",
    ),
    "Fonctionnement de Flutter": _lesson(
        intro=(
            "Quand l'état change, Flutter appelle build(), reconstruit les widgets affectés et "
            "met à jour le rendu efficacement. Les widgets sont des configs immuables ; l'état "
            "mutable vit dans State pour StatefulWidget."
        ),
        analogy="Mettre à jour la partition : seuls les musiciens concernés rejouent leur mesure.",
        definition="Pipeline : build → layout → paint ; déclenché par setState/notifications.",
        definitions=[
            {"term": "Rebuild", "definition": "Nouvel appel à build() après changement d'état."},
            {"term": "Element/RenderObject", "definition": "Couches internes liant widget au rendu."},
            {"term": "Immutabilité", "definition": "Widget recréé plutôt que muté in-place."},
        ],
        explanation=(
            "setState(() { count++; }) planifie un rebuild du State. const widgets sont réutilisés. "
            "Performance : limite la portée du rebuild. "
            "Examen : pourquoi muter une variable sans setState ne met pas à jour l'écran ?"
        ),
        code=(
            "import 'package:flutter/material.dart';\n\n"
            "void main() => runApp(const CounterApp());\n\n"
            "class CounterApp extends StatefulWidget {\n"
            "  const CounterApp({super.key});\n"
            "  @override\n"
            "  State<CounterApp> createState() => _CounterAppState();\n"
            "}\n\n"
            "class _CounterAppState extends State<CounterApp> {\n"
            "  int count = 0;\n"
            "  @override\n"
            "  Widget build(BuildContext context) {\n"
            "    return MaterialApp(\n"
            "      home: Scaffold(\n"
            "        body: Center(child: Text('$count')),\n"
            "        floatingActionButton: FloatingActionButton(\n"
            "          onPressed: () => setState(() => count++),\n"
            "          child: const Icon(Icons.add),\n"
            "        ),\n"
            "      ),\n"
            "    );\n"
            "  }\n"
            "}\n"
        ),
        extra_code=(
            "// count++ sans setState : valeur change en RAM, UI figée.\n"
        ),
        lines=[
            ("setState(() => count++)", "Mutation + demande de rebuild."),
            ("build(...)", "Reconstruit l'arbre de widgets."),
            ("Text('$count')", "Affichage lié à l'état."),
            ("const Icon", "Widget immuable réutilisable."),
        ],
        errors=[
            "Muter l'état sans setState.",
            "setState après dispose.",
            "Rebuild géant (tout dans un seul State).",
            "Confondre widget et element.",
        ],
        practices=[
            "État au niveau le plus bas possible.",
            "const pour sous-arbres stables.",
            "Vérifie mounted après async.",
            "Utilise Flutter DevTools pour le profilage.",
        ],
        question="Pourquoi les widgets sont-ils souvent immuables ?",
        source="https://docs.flutter.dev/ui",
    ),
    "Relation entre Dart et Flutter": _lesson(
        intro=(
            "Flutter est écrit en Dart et toute l'UI, la logique de callbacks, l'async et la null safety "
            "sont du Dart standard. Sans maîtriser Dart, les widgets restent incompris."
        ),
        analogy="Dart = grammaire ; Flutter = genre littéraire spécialisé interfaces.",
        definition="Flutter = SDK/UI ; Dart = langage (types, fonctions, POO, async).",
        definitions=[
            {"term": "Callback", "definition": "Fonction Dart passée à onPressed/onChanged."},
            {"term": "Package:flutter", "definition": "Import du framework widgets."},
            {"term": "Pub", "definition": "Gestionnaire de dépendances Dart utilisé par Flutter."},
        ],
        explanation=(
            "onPressed: () { } est une closure Dart. FutureBuilder consomme un Future Dart. "
            "Tu peux exécuter Dart console sans Flutter, pas l'inverse pour une app mobile complète. "
            "Examen : donne un exemple où une notion Dart apparaît dans un widget."
        ),
        code=(
            "import 'package:flutter/material.dart';\n\n"
            "int add(int a, int b) => a + b;\n\n"
            "void main() {\n"
            "  runApp(MaterialApp(\n"
            "    home: Scaffold(\n"
            "      body: Center(\n"
            "        child: ElevatedButton(\n"
            "          onPressed: () => print(add(2, 3)),\n"
            "          child: const Text('Calculer'),\n"
            "        ),\n"
            "      ),\n"
            "    ),\n"
            "  ));\n"
            "}\n"
        ),
        extra_code=(
            "Future<String> label() async => 'Chargé';\n"
            "// FutureBuilder<String>(future: label(), builder: ...)\n"
        ),
        lines=[
            ("int add(int a, int b)", "Fonction Dart pure."),
            ("onPressed: () => print(add(2, 3))", "Closure Dart dans widget."),
            ("import 'package:flutter/material.dart'", "Accès au framework."),
            ("async Future", "Utilisable avec widgets de chargement."),
        ],
        errors=[
            "Apprendre les widgets sans variables/fonctions Dart.",
            "Ignorer null safety dans les modèles de données UI.",
            "Confondre SDK Flutter et langage Dart.",
            "Oublier les imports material.dart.",
        ],
        practices=[
            "Maîtrise modules 1–7 avant module 8+.",
            "Relie chaque widget à une notion Dart (fonction, classe, Future).",
            "Exécute des scripts Dart purs pour réviser.",
            "Lis docs.flutter.dev/ui dès que tu bloques.",
        ],
        question="Donne un exemple où un concept Dart apparaît dans un widget Flutter.",
        source="https://docs.flutter.dev/ui",
    ),
    "Création d'un projet": _lesson(
        intro=(
            "La CLI `flutter create` génère un projet prêt à lancer avec main.dart, pubspec.yaml "
            "et dossiers plateforme. C'est la première étape après l'installation du SDK."
        ),
        analogy="Recevoir un chantier borné avec fondations et dossiers techniques.",
        definition="Initialisation d'un package Flutter via outils officiels.",
        definitions=[
            {"term": "flutter create", "definition": "Commande de scaffolding."},
            {"term": "pubspec.yaml", "definition": "Métadonnées, dépendances, assets."},
            {"term": "flutter run", "definition": "Compile et lance sur device/émulateur."},
        ],
        explanation=(
            "`flutter create mon_app` puis `cd mon_app` et `flutter run`. "
            "Options : --org, --platforms. Ne modifie pas pubspec sans `flutter pub get`. "
            "Examen : quel fichier décrit les dépendances ? pubspec.yaml."
        ),
        code=(
            "// Terminal (hors Dart)\n"
            "// flutter create flutter_learning_studio\n"
            "// cd flutter_learning_studio\n"
            "// flutter pub get\n"
            "// flutter run\n"
        ),
        extra_code=(
            "import 'package:flutter/material.dart';\n\n"
            "void main() {\n"
            "  runApp(const MaterialApp(home: Scaffold(body: Text('Projet créé'))));\n"
            "}\n"
        ),
        lines=[
            ("flutter create", "Génère l'arborescence standard."),
            ("pubspec.yaml", "Déclare flutter_sdk et packages."),
            ("flutter pub get", "Télécharge les dépendances."),
            ("flutter run", "Build + déploiement."),
        ],
        errors=[
            "Lancer sans device/émulateur configuré.",
            "Oublier flutter pub get après edit pubspec.",
            "Renommer le projet sans mettre à jour package/import.",
            "Modifier android/ sans comprendre le build Gradle.",
        ],
        practices=[
            "Lis le main.dart généré ligne par ligne.",
            "Garde pubspec minimal et propre.",
            "Versionne avec git dès la création.",
            "Suivre docs.flutter.dev/get-started/install.",
        ],
        question="Quel fichier décrit les dépendances d'un projet Flutter ?",
        source="https://docs.flutter.dev/get-started",
    ),
    "Structure des dossiers": _lesson(
        intro=(
            "lib/ contient ton code Dart. test/ les tests. android/, ios/, web/... hébergent "
            "la configuration native. pubspec.yaml à la racine centralise dépendances et assets."
        ),
        analogy="Maison : lib = pièces habitables ; dossiers plateforme = fondations techniques.",
        definition="Organisation standard imposée par flutter create.",
        definitions=[
            {"term": "lib/", "definition": "Code source principal de l'app."},
            {"term": "assets", "definition": "Images/fonts déclarés dans pubspec."},
            {"term": "analysis_options.yaml", "definition": "Règles linter/analyzer."},
        ],
        explanation=(
            "Point d'entrée habituel : lib/main.dart. Organise par feature : lib/screens, lib/widgets. "
            "Assets non déclarés → runtime error. "
            "Examen : où placer le code Dart principal ? → lib/."
        ),
        code=(
            "// Arborescence typique :\n"
            "// lib/main.dart\n"
            "// lib/screens/home_screen.dart\n"
            "// pubspec.yaml\n"
            "// test/widget_test.dart\n"
        ),
        extra_code=(
            "import 'package:flutter/material.dart';\n"
            "// import 'screens/home_screen.dart'; // imports relatifs ou package:\n"
        ),
        lines=[
            ("lib/main.dart", "Entrée et runApp."),
            ("pubspec.yaml", "Dépendances + flutter: assets:"),
            ("test/", "Tests widget/unit."),
            ("android/ios/", "Config build native."),
        ],
        errors=[
            "Code métier dispersé hors lib sans structure.",
            "Images utilisées mais non listées dans pubspec.",
            "Tout dans un seul main.dart de 2000 lignes.",
            "Ignorer analysis_options (qualité).",
        ],
        practices=[
            "Organise par features dès le module 8.",
            "Un fichier = une responsabilité claire.",
            "Déclare assets explicitement.",
            "Lance flutter analyze régulièrement.",
        ],
        question="Où place-t-on le code Dart principal ?",
        source="https://docs.flutter.dev/get-started",
    ),
    "Point d'entrée main()": _lesson(
        intro=(
            "Comme en Dart pur, `void main()` est le point d'entrée. En Flutter, main appelle "
            "souvent runApp et éventuellement initialise bindings (WidgetsFlutterBinding)."
        ),
        analogy="Interrupteur général du bâtiment avant d'allumer les pièces (widgets).",
        definition="main() = première fonction exécutée au démarrage de l'isolate.",
        definitions=[
            {"term": "main()", "definition": "Entrée du programme Dart/Flutter."},
            {"term": "ensureInitialized", "definition": "WidgetsFlutterBinding.ensureInitialized() avant plugins."},
            {"term": "runZonedGuarded", "definition": "Capture erreurs globales au démarrage."},
        ],
        explanation=(
            "Minimal : `void main() { runApp(const MyApp()); }`. "
            "Avant Firebase/plugins : `WidgetsFlutterBinding.ensureInitialized();`. "
            "Examen : que fait-on généralement dans main Flutter ? → runApp + init légère."
        ),
        code=(
            "import 'package:flutter/material.dart';\n\n"
            "void main() {\n"
            "  runApp(const MaterialApp(\n"
            "    home: Scaffold(body: Center(child: Text('main()'))),\n"
            "  ));\n"
            "}\n"
        ),
        extra_code=(
            "import 'package:flutter/material.dart';\n\n"
            "void main() async {\n"
            "  WidgetsFlutterBinding.ensureInitialized();\n"
            "  // await initServices();\n"
            "  runApp(const MaterialApp(home: Scaffold(body: Text('Init'))));\n"
            "}\n"
        ),
        lines=[
            ("void main()", "Point d'entrée obligatoire."),
            ("runApp(...)", "Monte l'arbre UI."),
            ("ensureInitialized()", "Prépare le binding Flutter."),
            ("async main", "Possible si init async avant runApp."),
        ],
        errors=[
            "Oublier runApp.",
            "Logique UI massive dans main.",
            "Plugin natif sans ensureInitialized.",
            "Plusieurs runApp non maîtrisés.",
        ],
        practices=[
            "Garde main court et lisible.",
            "Délègue MyApp dans un fichier dédié.",
            "Init async documentée avant runApp.",
            "Évite side effects cachés dans main.",
        ],
        question="Que fait-on généralement dans main() d'une app Flutter ?",
        source="https://docs.flutter.dev/ui",
    ),
    "Fonction runApp()": _lesson(
        intro=(
            "runApp(widget) attache le widget racine au binding Flutter et commence le cycle "
            "build/layout/paint. Un seul arbre racine actif par défaut."
        ),
        analogy="Planter l'arbre UI dans le sol de l'écran.",
        definition="Bootstrap de l'interface : prend un Widget et devient racine.",
        definitions=[
            {"term": "runApp", "definition": "Fonction top-level du package widgets."},
            {"term": "Root widget", "definition": "Souvent MaterialApp ou CupertinoApp."},
            {"term": "Binding", "definition": "Lien entre framework et plateforme."},
        ],
        explanation=(
            "Signature : `void runApp(Widget app)`. Sans lui, écran blanc. "
            "Ne confonds pas avec runZoned/run — runApp est spécifique Flutter. "
            "Examen : rôle ? Attacher le widget racine et lancer le pipeline UI."
        ),
        code=(
            "import 'package:flutter/material.dart';\n\n"
            "class Root extends StatelessWidget {\n"
            "  const Root({super.key});\n"
            "  @override\n"
            "  Widget build(BuildContext context) {\n"
            "    return const MaterialApp(home: Scaffold(body: Text('runApp')));\n"
            "  }\n"
            "}\n\n"
            "void main() {\n"
            "  runApp(const Root());\n"
            "}\n"
        ),
        extra_code=(
            "// runApp(const MyApp()); // une seule fois au démarrage\n"
        ),
        lines=[
            ("runApp(const Root())", "Passe le widget racine."),
            ("class Root extends StatelessWidget", "Racine typique."),
            ("MaterialApp", "Enveloppe Material recommandée."),
            ("void runApp(Widget app)", "API officielle widgets."),
        ],
        errors=[
            "Appeler runApp plusieurs fois sans hot restart maîtrisé.",
            "Passer un widget non const alors que possible.",
            "Oublier MaterialApp/CupertinoApp au-dessus.",
            "runApp avec null (impossible en typage fort).",
        ],
        practices=[
            "Un seul runApp au démarrage.",
            "Racine = MyApp dédiée.",
            "Utilise const constructors.",
            "Lien api.flutter.dev runApp.",
        ],
        question="Quel est le rôle de runApp ?",
        source="https://api.flutter.dev/flutter/widgets/runApp.html",
    ),
    "MaterialApp": _lesson(
        intro=(
            "MaterialApp configure le thème Material, la route initiale, les routes nommées "
            "et les localisations. C'est le widget racine habituel pour apps Material Design."
        ),
        analogy="Hall d'entrée qui définit le style global de l'immeuble (couleurs, navigation).",
        definition="Widget applicatif Material : home, theme, routes, title.",
        definitions=[
            {"term": "theme", "definition": "ThemeData global (couleurs, typographie)."},
            {"term": "home", "definition": "Widget de l'écran initial."},
            {"term": "routes", "definition": "Map nom → builder pour navigation."},
        ],
        explanation=(
            "Minimal : MaterialApp(home: Scaffold(...)). Ajoute theme: ThemeData(...). "
            "debugShowCheckedModeBanner: false pour masquer la bannière DEBUG. "
            "Examen : cite 2 propriétés → home et theme (ou routes)."
        ),
        code=(
            "import 'package:flutter/material.dart';\n\n"
            "void main() {\n"
            "  runApp(MaterialApp(\n"
            "    title: 'Learning Studio',\n"
            "    theme: ThemeData(colorSchemeSeed: Colors.indigo),\n"
            "    home: const Scaffold(\n"
            "      body: Center(child: Text('MaterialApp')),\n"
            "    ),\n"
            "  ));\n"
            "}\n"
        ),
        extra_code=(
            "MaterialApp(\n"
            "  routes: {\n"
            "    '/': (_) => const Home(),\n"
            "    '/settings': (_) => const Settings(),\n"
            "  },\n"
            ");\n"
        ),
        lines=[
            ("title:", "Nom pour OS/tasks manager."),
            ("theme: ThemeData", "Style global."),
            ("home:", "Premier écran."),
            ("routes:", "Navigation nommée."),
        ],
        errors=[
            "Imbriquer plusieurs MaterialApp inutilement.",
            "Oublier home ou initialRoute cohérente.",
            "Thème incohérent avec les maquettes.",
            "Confondre MaterialApp et Scaffold.",
        ],
        practices=[
            "Un MaterialApp à la racine.",
            "Centralise ThemeData.",
            "Nomme les routes explicitement.",
            "Consulte api.flutter.dev MaterialApp.",
        ],
        question="Cite 2 propriétés importantes de MaterialApp.",
        source="https://api.flutter.dev/flutter/material/MaterialApp-class.html",
    ),
    "Scaffold": _lesson(
        intro=(
            "Scaffold implémente la structure Material d'une page : AppBar, Drawer, body, FAB, "
            "BottomNavigationBar. Chaque écran « plein » utilise souvent un Scaffold."
        ),
        analogy="Châssis d'une page web : header, contenu, bouton d'action flottant.",
        definition="Layout de haut niveau Material pour une route/écran.",
        definitions=[
            {"term": "appBar", "definition": "Barre supérieure (AppBar)."},
            {"term": "body", "definition": "Zone principale scrollable ou non."},
            {"term": "floatingActionButton", "definition": "Bouton d'action principal flottant."},
        ],
        explanation=(
            "docs : Scaffold est le conteneur top-level typique sous MaterialApp. "
            "body reçoit la majorité du contenu. "
            "Examen : 2 propriétés → appBar et body (ou FAB)."
        ),
        code=(
            "import 'package:flutter/material.dart';\n\n"
            "void main() => runApp(MaterialApp(\n"
            "      home: Scaffold(\n"
            "        appBar: AppBar(title: const Text('Module 8')),\n"
            "        body: const Center(child: Text('Corps de page')),\n"
            "        floatingActionButton: FloatingActionButton(\n"
            "          onPressed: () {},\n"
            "          child: const Icon(Icons.edit),\n"
            "        ),\n"
            "      ),\n"
            "    ));\n"
        ),
        extra_code=(
            "Scaffold(\n"
            "  drawer: Drawer(child: ListTile(title: Text('Menu'))),\n"
            "  body: Text('Contenu'),\n"
            ");\n"
        ),
        lines=[
            ("appBar: AppBar", "Titre et actions haut."),
            ("body:", "Contenu central."),
            ("floatingActionButton:", "Action principale."),
            ("drawer:", "Menu latéral optionnel."),
        ],
        errors=[
            "Scaffold dans Scaffold sans besoin (double barres).",
            "Oublier SafeArea sur contenus sensibles.",
            "Body sans gestion overflow scroll.",
            "Confondre avec MaterialApp.",
        ],
        practices=[
            "Un Scaffold par écran en général.",
            "Body structuré (Column/ListView).",
            "FAB pour une action claire.",
            "Respecte Material guidelines.",
        ],
        question="Cite 2 propriétés importantes de Scaffold.",
        source="https://api.flutter.dev/flutter/material/Scaffold-class.html",
    ),
    "BuildContext": _lesson(
        intro=(
            "BuildContext identifie la position d'un widget dans l'arbre. Il sert à remonter "
            "l'arbre pour Theme, MediaQuery, Navigator, ScaffoldMessenger."
        ),
        analogy="Adresse postale d'un widget dans la ville des composants.",
        definition="Handle sur Element ; passé à build() et aux callbacks.",
        definitions=[
            {"term": "context", "definition": "Paramètre BuildContext de build()."},
            {"term": "of(context)", "definition": "Pattern pour lire un ancêtre (Theme.of)."},
            {"term": "mounted", "definition": "State encore dans l'arbre après async."},
        ],
        explanation=(
            "Theme.of(context).textTheme, Navigator.of(context).push(...). "
            "Après await, vérifie `if (!context.mounted) return;` (Flutter 3.7+). "
            "Examen : à quoi sert BuildContext ? Localiser et accéder aux services ancêtres."
        ),
        code=(
            "import 'package:flutter/material.dart';\n\n"
            "class Demo extends StatelessWidget {\n"
            "  const Demo({super.key});\n"
            "  @override\n"
            "  Widget build(BuildContext context) {\n"
            "    final color = Theme.of(context).colorScheme.primary;\n"
            "    return Scaffold(\n"
            "      body: Center(\n"
            "        child: Text('Context', style: TextStyle(color: color)),\n"
            "      ),\n"
            "    );\n"
            "  }\n"
            "}\n"
        ),
        extra_code=(
            "ElevatedButton(\n"
            "  onPressed: () {\n"
            "    ScaffoldMessenger.of(context).showSnackBar(\n"
            "      const SnackBar(content: Text('OK')),\n"
            "    );\n"
            "  },\n"
            "  child: const Text('Snack'),\n"
            ");\n"
        ),
        lines=[
            ("build(BuildContext context)", "Reçoit le contexte."),
            ("Theme.of(context)", "Remonte jusqu'au Theme."),
            ("colorScheme.primary", "Couleur du thème actif."),
            ("ScaffoldMessenger.of(context)", "Affiche SnackBar."),
        ],
        errors=[
            "Utiliser context après async sans mounted.",
            "Context d'un autre arbre (mauvais widget).",
            "Navigator.of sur mauvais context (pas de route).",
            "Stocker context dans une variable longue durée.",
        ],
        practices=[
            "Passe context aux helpers qui en ont besoin.",
            "Vérifie mounted après await en State.",
            "Utilise Builder si besoin d'un sous-context.",
            "Lis api BuildContext.",
        ],
        question="À quoi sert BuildContext ?",
        source="https://api.flutter.dev/flutter/widgets/BuildContext-class.html",
    ),
    "Arbre des widgets": _lesson(
        intro=(
            "L'UI Flutter est une hiérarchie : chaque widget a un parent (single-child) ou une "
            "liste d'enfants. MaterialApp → Scaffold → Column → Text..."
        ),
        analogy="Arbre généalogique : ancêtres thème/navigator, descendants visuels.",
        definition="Widget tree = structure composée récursivement par build().",
        definitions=[
            {"term": "Parent/child", "definition": "Relation de composition widgets."},
            {"term": "Subtree", "definition": "Portion de l'arbre sous un nœud."},
            {"term": "Rebuild", "definition": "Régénération d'une branche de l'arbre."},
        ],
        explanation=(
            "Chaque widget est une configuration ; l'élément/render traduit en layout. "
            "Extraire des sous-widgets clarifie l'arbre. "
            "Examen : pourquoi « arbre » ? Parce que la structure est hiérarchique unique racine."
        ),
        code=(
            "import 'package:flutter/material.dart';\n\n"
            "void main() => runApp(MaterialApp(\n"
            "      home: Scaffold(\n"
            "        body: Column(\n"
            "          crossAxisAlignment: CrossAxisAlignment.start,\n"
            "          children: const [\n"
            "            Text('Parent: Column'),\n"
            "            Text('Enfant 1'),\n"
            "            Text('Enfant 2'),\n"
            "          ],\n"
            "        ),\n"
            "      ),\n"
            "    ));\n"
        ),
        extra_code=(
            "class TitleBlock extends StatelessWidget {\n"
            "  const TitleBlock({super.key});\n"
            "  @override\n"
            "  Widget build(BuildContext context) => const Text('Extrait');\n"
            "}\n"
        ),
        lines=[
            ("MaterialApp", "Ancêtre thème/routes."),
            ("Column(children: [", "Liste d'enfants widgets."),
            ("Text('Enfant 1')", "Feuille de l'arbre."),
            ("TitleBlock()", "Sous-arbre réutilisable."),
        ],
        errors=[
            "Arbre trop profond illisible.",
            "Oublier que tout est widget (même padding).",
            "Mélanger responsabilités dans un même build.",
            "Ne pas visualiser contraintes parent-enfant.",
        ],
        practices=[
            "Dessine l'arbre sur papier avant de coder.",
            "Extrais widgets privés (_Header()).",
            "Utilise Flutter Inspector.",
            "Compose plutôt qu'hériter.",
        ],
        question="Pourquoi parle-t-on d'arbre des widgets ?",
        source="https://docs.flutter.dev/ui",
    ),
    # ─── Module 9 : Widgets fondamentaux ───────────────────────────────────────
    "Text": _lesson(
        intro="Text affiche une chaîne Unicode à l'écran avec style, alignement et gestion du débordement.",
        analogy="Étiquette imprimée : le contenu et la mise en forme peuvent varier.",
        definition="Widget de présentation typographique (data + TextStyle).",
        definitions=[
            {"term": "TextStyle", "definition": "Police, taille, couleur, graisse."},
            {"term": "overflow", "definition": "Comportement si texte trop long (ellipsis)."},
            {"term": "Text.rich", "definition": "Texte avec spans multiples styles."},
        ],
        explanation=(
            "Utilise `Text('Bonjour', style: TextStyle(fontSize: 18))` ou hérite de `Theme.of(context).textTheme`. "
            "Pour l'examen : cite style, maxLines, overflow. const Text si la string est const."
        ),
        code="const Text('Flutter Learning Studio', style: TextStyle(fontSize: 22, fontWeight: FontWeight.bold))",
        extra_code="Text('Long texte...', maxLines: 1, overflow: TextOverflow.ellipsis)",
        lines=[
            ("Text('...')", "Widget feuille de texte."),
            ("style: TextStyle", "Personnalise l'apparence."),
            ("fontWeight: FontWeight.bold", "Graisse typographique."),
            ("overflow: TextOverflow.ellipsis", "Tronque avec …"),
        ],
        errors=["Texte long sans ellipsis dans Row", "Couleur illisible sur fond", "Oublier la localisation future", "Hardcoder styles partout"],
        practices=["Thème pour styles globaux", "const Text quand possible", "Semantics pour accessibilité", "maxLines sur listes"],
        question="Comment changer la taille d'un Text ?",
        source="https://api.flutter.dev/flutter/widgets/Text-class.html",
    ),
    "Container": _lesson(
        intro="Container est un widget fourre-tout : marges, padding, contraintes, décoration, alignement, enfant unique.",
        analogy="Boîte en carton configurable autour d'un objet.",
        definition="Widget de commodité combinant painting + layout.",
        definitions=[
            {"term": "decoration", "definition": "BoxDecoration (couleur, bordure, rayon)."},
            {"term": "margin", "definition": "Espace extérieur (Container.margin)."},
            {"term": "constraints", "definition": "BoxConstraints optionnelles imposées."},
        ],
        explanation=(
            "Pratique pour prototyper ; docs recommandent Padding/SizedBox/DecoratedBox quand c'est suffisant. "
            "Ne mets pas color ET decoration.color en conflit."
        ),
        code=(
            "Container(\n"
            "  margin: const EdgeInsets.all(8),\n"
            "  padding: const EdgeInsets.all(16),\n"
            "  decoration: BoxDecoration(\n"
            "    color: Colors.blue.shade50,\n"
            "    borderRadius: BorderRadius.circular(12),\n"
            "  ),\n"
            "  child: const Text('Leçon'),\n"
            ")"
        ),
        extra_code="SizedBox(width: 100, height: 40, child: ElevatedButton(onPressed: () {}, child: Text('OK')))",
        lines=[
            ("margin:", "Espace hors de la boîte."),
            ("padding:", "Espace intérieur."),
            ("decoration: BoxDecoration", "Fond et coins arrondis."),
            ("child:", "Unique enfant."),
        ],
        errors=["Container imbriqués inutiles", "color + decoration conflict", "Pas de child (taille zéro)", "Ignorer constraints"],
        practices=["Préfère widgets simples si possible", "Comprendre box model", "decoration pour fond/bordure", "Tests petits écrans"],
        question="Quand préférer Padding à Container ?",
        source="https://api.flutter.dev/flutter/widgets/Container-class.html",
    ),
    "Row": _lesson(
        intro="Row dispose ses enfants horizontalement sur l'axe principal (main axis).",
        analogy="Livres alignés sur une étagère de gauche à droite.",
        definition="Flex horizontal ; mainAxis horizontal, crossAxis vertical.",
        definitions=[
            {"term": "mainAxisAlignment", "definition": "Répartition le long de l'axe horizontal."},
            {"term": "crossAxisAlignment", "definition": "Alignement vertical des enfants."},
            {"term": "Expanded", "definition": "Enfant Flex qui prend l'espace restant."},
        ],
        explanation="Overflow horizontal → erreur jaune/noire. Utilise Expanded/Flexible pour textes longs.",
        code=(
            "Row(\n"
            "  children: [\n"
            "    const Icon(Icons.star, color: Colors.amber),\n"
            "    const SizedBox(width: 8),\n"
            "    const Expanded(child: Text('Titre long qui ne déborde pas')),\n"
            "  ],\n"
            ")"
        ),
        extra_code="Row(mainAxisAlignment: MainAxisAlignment.spaceBetween, children: [Text('A'), Text('B')])",
        lines=[
            ("Row(", "Axe principal horizontal."),
            ("children:", "Liste ordonnée gauche→droite."),
            ("SizedBox(width: 8)", "Espacement fixe."),
            ("Expanded", "Remplit la largeur restante."),
        ],
        errors=["Overflow RenderFlex", "Expanded hors Flex parent", "Oublier mainAxisSize", "Trop d'enfants non scrollables"],
        practices=["Expanded pour Text long", "SizedBox pour gaps", "spaceBetween pour barres d'outil", "docs.flutter.dev/ui/layout"],
        question="Quel est l'axe principal d'une Row ?",
        source="https://docs.flutter.dev/ui/layout",
    ),
    "Column": _lesson(
        intro="Column empile ses enfants verticalement ; c'est le layout le plus courant dans body.",
        analogy="Pile d'assiettes du haut vers le bas.",
        definition="Flex vertical ; mainAxis vertical, crossAxis horizontal.",
        definitions=[
            {"term": "crossAxisAlignment", "definition": "Alignement horizontal dans Column."},
            {"term": "MainAxisSize", "definition": "min vs max hauteur utilisée."},
            {"term": "Spacer", "definition": "Expanded vide pour pousser les éléments."},
        ],
        explanation="ListView dans Column sans Expanded → overflow. Enveloppe ListView avec Expanded.",
        code=(
            "Column(\n"
            "  crossAxisAlignment: CrossAxisAlignment.stretch,\n"
            "  children: [\n"
            "    const Text('Titre', style: TextStyle(fontSize: 20)),\n"
            "    const SizedBox(height: 8),\n"
            "    const Text('Sous-titre'),\n"
            "  ],\n"
            ")"
        ),
        extra_code="Column(children: [Text('Haut'), Spacer(), Text('Bas')])",
        lines=[
            ("Column(", "Axe principal vertical."),
            ("crossAxisAlignment: stretch", "Étire horizontalement."),
            ("SizedBox(height: 8)", "Écart vertical."),
            ("Spacer()", "Pousse vers extrémités."),
        ],
        errors=["ListView non Expanded dans Column", "Overflow vertical", "mainAxisSize max inutile", "Center mal placé"],
        practices=["Expanded pour listes", "Échelle d'espacement 8px", "Extraire sections en widgets", "stretch pour boutons pleine largeur"],
        question="Quel est l'axe principal d'une Column ?",
        source="https://docs.flutter.dev/ui/layout",
    ),
    "Stack": _lesson(
        intro="Stack superpose les enfants ; le dernier enfant est dessiné au-dessus.",
        analogy="Calques Photoshop empilés.",
        definition="Layout avec positionnement absolu optionnel via Positioned.",
        definitions=[
            {"term": "Positioned", "definition": "Enfant positionné top/left/right/bottom dans Stack."},
            {"term": "alignment", "definition": "Alignement par défaut des non-positioned."},
            {"term": "fit", "definition": "StackFit pour expansion des enfants."},
        ],
        explanation="Badges, avatars avec statut, images avec overlay texte.",
        code=(
            "Stack(\n"
            "  alignment: Alignment.bottomRight,\n"
            "  children: [\n"
            "    Container(width: 120, height: 120, color: Colors.grey.shade300),\n"
            "    const Positioned(right: 4, bottom: 4, child: Icon(Icons.check_circle, color: Colors.green)),\n"
            "  ],\n"
            ")"
        ),
        extra_code="Stack(children: [Image.network('...'), Center(child: CircularProgressIndicator())])",
        lines=[
            ("Stack(", "Superposition Z-order."),
            ("alignment:", "Pour enfants non positionnés."),
            ("Positioned(right: 4", "Coordonnées dans le Stack."),
            ("children order", "Dernier = au-dessus."),
        ],
        errors=["Oublier taille du Stack (parent constraints)", "Positioned partiel ambigu", "Trop de calques lourds", "Clip none overflow"],
        practices=["Positioned pour badges", "Limiter profondeur", "clipBehavior si besoin", "Tester sur petits écrans"],
        question="Quel widget superpose des enfants ?",
        source="https://docs.flutter.dev/ui/layout",
    ),
    "Center": _lesson(
        intro="Center aligne son enfant unique au milieu de l'espace offert par le parent.",
        analogy="Objet au centre exact d'une table.",
        definition="Align avec alignment: Alignment.center.",
        definitions=[
            {"term": "Center", "definition": "Raccourci vers center alignment."},
            {"term": "Constraints", "definition": "Center ne force pas la taille du parent."},
            {"term": "Align", "definition": "Généralisation avec Alignment.*."},
        ],
        explanation="Hello world classique : Scaffold body: Center(child: Text(...)). Le parent doit souvent expand (body).",
        code="Center(child: Text('Bienvenue dans Flutter'))",
        extra_code="Scaffold(body: Center(child: Column(mainAxisSize: MainAxisSize.min, children: [Text('A'), Text('B')])))",
        lines=[
            ("Center(child:", "Centre l'enfant."),
            ("Text('Bienvenue", "Contenu centré."),
            ("mainAxisSize: min", "Column compacte centrée."),
            ("Scaffold body:", "Parent typique expansé."),
        ],
        errors=["Croire que Center agrandit le Scaffold", "Multiples enfants sans Column", "Center dans Row sans Expanded", "Confondre avec Align"],
        practices=["Idéal démos courtes", "Combine Column min pour groupes", "Align pour coins", "Comprendre constraints"],
        question="Que fait Center ?",
        source="https://api.flutter.dev/flutter/widgets/Center-class.html",
    ),
    "Padding": _lesson(
        intro=(
            "Padding (widget) ajoute de l'espace intérieur autour de son enfant — concept clé aussi en mise en page "
            "(module 10) : l'espace entre bord et contenu, distinct de la marge extérieure."
        ),
        analogy="Passe-partout autour d'une photo : la marge extérieure est ailleurs (Container.margin).",
        definition="Widget + notion layout : inset intérieur via EdgeInsets.",
        definitions=[
            {"term": "EdgeInsets", "definition": "all, only, symmetric, fromLTRB."},
            {"term": "Padding widget", "definition": "Applique insets sans décorer."},
            {"term": "SafeArea", "definition": "Padding automatique zones système (encoche)."},
        ],
        explanation=(
            "`Padding(padding: EdgeInsets.all(16), child: ...)` aère l'UI. "
            "Cohérence 8/16/24 px. Ne confonds pas avec margin (extérieur). "
            "Modules 9 et 10 : même titre, même compétence — widget et principe design."
        ),
        code=(
            "Padding(\n"
            "  padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 12),\n"
            "  child: const Text('Contenu aéré'),\n"
            ")"
        ),
        extra_code="SafeArea(child: Padding(padding: EdgeInsets.all(16), child: ListView(...)))",
        lines=[
            ("EdgeInsets.symmetric", "Horizontal / vertical."),
            ("Padding widget", "Espace intérieur pur."),
            ("SafeArea", "Évite encoches/barres système."),
            ("margin vs padding", "Extérieur vs intérieur."),
        ],
        errors=["Padding excessif partout", "Confondre margin/padding", "Oublier SafeArea sur mobile", "Insets incohérents"],
        practices=["Échelle 8pt", "Padding plutôt que Container si seul besoin", "SafeArea sur écrans pleins", "Documente tokens d'espacement"],
        question="Quelle propriété EdgeInsets utilise-t-on souvent avec Padding ?",
        source="https://api.flutter.dev/flutter/widgets/Padding-class.html",
    ),
    "SizedBox": _lesson(
        intro="SizedBox impose width/height ou sert d'espace vide fixe entre widgets.",
        analogy="Cale de bois d'épaisseur précise entre deux pièces.",
        definition="Boîte de dimensions contraintes ; SizedBox.shrink() pour zéro.",
        definitions=[
            {"term": "width / height", "definition": "Taille explicite du child ou vide."},
            {"term": "SizedBox.expand", "definition": "Remplit l'espace parent."},
            {"term": "Gap", "definition": "Pattern SizedBox comme séparateur."},
        ],
        explanation="SizedBox(height: 8) entre deux Text dans Column — pattern examen.",
        code="Column(children: [Text('Module 9'), const SizedBox(height: 12), Text('Widgets')])",
        extra_code="SizedBox(width: 48, height: 48, child: IconButton(icon: Icon(Icons.menu), onPressed: () {}))",
        lines=[
            ("SizedBox(height: 12)", "Espace vertical fixe."),
            ("width: 48, height: 48", "Zone de tap carrée."),
            ("Column(children:", "Contexte vertical."),
            ("SizedBox.shrink()", "Widget vide minimal."),
        ],
        errors=["SizedBox énorme au lieu de Expanded", "Oublier const", "Remplacer Flexible à tort", "Dimensions 0 invisibles"],
        practices=["Gaps cohérents 8/12/16", "Carrés pour boutons icône", "expand rarement", "Préfère à Container vide"],
        question="Comment espacer deux Text dans une Column ?",
        source="https://api.flutter.dev/flutter/widgets/SizedBox-class.html",
    ),
    "Image": _lesson(
        intro="Image charge et affiche des bitmaps depuis asset, network, file ou memory.",
        analogy="Cadre photo connecté à une source.",
        definition="Widget Image.* avec fit, alignment, loadingBuilder.",
        definitions=[
            {"term": "Image.asset", "definition": "Depuis pubspec flutter: assets."},
            {"term": "Image.network", "definition": "URL HTTP(S) avec cache."},
            {"term": "BoxFit", "definition": "cover, contain, fill…"},
        ],
        explanation="Déclare assets dans pubspec.yaml. Utilise errorBuilder/loadingBuilder pour UX robuste.",
        code="Image.network('https://flutter.dev/assets/images/shared/brand/flutter/logo/flutter-lockup.png', width: 200)",
        extra_code=(
            "// pubspec:\n"
            "// flutter:\n"
            "//   assets:\n"
            "//     - assets/logo.png\n"
            "Image.asset('assets/logo.png', fit: BoxFit.contain)"
        ),
        lines=[
            ("Image.network", "Source distante."),
            ("width: 200", "Contrainte largeur."),
            ("fit: BoxFit.contain", "Ratio préservé."),
            ("assets dans pubspec", "Obligatoire pour asset."),
        ],
        errors=["Asset non déclaré", "Pas de gestion erreur réseau", "Images géantes non redimensionnées", "HTTP non sécurisé en prod"],
        practices=["errorBuilder", "cacheWidth/cacheHeight", "Assets organisés", "Placeholders"],
        question="Que faut-il pour utiliser Image.asset ?",
        source="https://api.flutter.dev/flutter/widgets/Image-class.html",
    ),
    "Icon": _lesson(
        intro="Icon affiche un glyphe de la bibliothèque Icons (Material) ou CupertinoIcons.",
        analogy="Pictogramme universel de signalétique.",
        definition="Widget léger basé sur IconData.",
        definitions=[
            {"term": "Icons.*", "definition": "Constantes Material IconData."},
            {"term": "IconButton", "definition": "Icône cliquable avec zone de tap."},
            {"term": "color / size", "definition": "Personnalisation visuelle."},
        ],
        explanation="Icon(Icons.home) dans AppBar actions. Couleur via theme ou explicite.",
        code="const Icon(Icons.school, color: Colors.indigo, size: 28)",
        extra_code="IconButton(icon: Icon(Icons.search), tooltip: 'Rechercher', onPressed: () {})",
        lines=[
            ("Icons.school", "Glyphe Material."),
            ("size: 28", "Taille en logical pixels."),
            ("IconButton", "Interaction tap."),
            ("tooltip", "Accessibilité desktop/web."),
        ],
        errors=["Icône seule sans sémantique", "Taille illisible", "Trop de couleurs", "Mauvais icône métier"],
        practices=["Couleurs Theme", "tooltips/semantics", "Tailles 24 par défaut", "Cohérence icon set"],
        question="Comment afficher une icône étoile ?",
        source="https://api.flutter.dev/flutter/widgets/Icon-class.html",
    ),
    "ElevatedButton": _lesson(
        intro="ElevatedButton est le bouton Material surélevé pour actions primaires.",
        analogy="Gros bouton « Valider » sur un formulaire.",
        definition="Bouton avec elevation ; onPressed obligatoire sauf désactivation (null).",
        definitions=[
            {"term": "onPressed", "definition": "VoidCallback? — null désactive."},
            {"term": "style", "definition": "ButtonStyle depuis Theme ou custom."},
            {"term": "child", "definition": "Souvent Text ou Row icône+texte."},
        ],
        explanation="Un CTA principal par zone. onPressed: null → bouton grisé non cliquable.",
        code=(
            "ElevatedButton(\n"
            "  onPressed: () => print('Validé'),\n"
            "  child: const Text('Commencer la leçon'),\n"
            ")"
        ),
        extra_code="ElevatedButton.icon(onPressed: () {}, icon: Icon(Icons.play_arrow), label: Text('Lire'))",
        lines=[
            ("onPressed:", "Action au tap."),
            ("child: Text", "Libellé visible."),
            ("onPressed: null", "État désactivé."),
            ("ElevatedButton.icon", "Variante avec icône."),
        ],
        errors=["Plusieurs CTA primaires", "onPressed vide silencieux", "Pas de feedback chargement", "Texte trop long sans wrap"],
        practices=["Verbes d'action", "Désactive pendant async", "styleFrom Theme", "Un primaire par écran"],
        question="Que se passe-t-il si onPressed est null ?",
        source="https://api.flutter.dev/flutter/material/ElevatedButton-class.html",
    ),
    "TextButton": _lesson(
        intro="TextButton est plat, pour actions secondaires ou liens dans un dialog.",
        analogy="Lien « Annuler » discret sous le bouton principal.",
        definition="Bouton Material faible emphase.",
        definitions=[
            {"term": "TextButton", "definition": "Pas d'élévation par défaut."},
            {"term": "TextButton.styleFrom", "definition": "Personnalisation padding/couleur."},
            {"term": "Dialog", "definition": "Actions Annuler souvent TextButton."},
        ],
        explanation="Paire Elevated + TextButton dans AlertDialog actions.",
        code="TextButton(onPressed: () => print('Annuler'), child: const Text('Annuler'))",
        extra_code="AlertDialog(actions: [TextButton(onPressed: () => Navigator.pop(context), child: Text('OK'))])",
        lines=[
            ("TextButton(", "Action secondaire."),
            ("onPressed:", "Callback."),
            ("child: Text('Annuler')", "Libellé."),
            ("AlertDialog actions", "Contexte typique."),
        ],
        errors=["Contraste faible sur fond", "Trop de TextButton concurrents", "Même style que lien web sans affordance", "Zone tap trop petite"],
        practices=["Secondaire vs Elevated", "Dialogs : OK/Annuler", "Padding suffisant", "Theme textButtonTheme"],
        question="Quand préférer TextButton à ElevatedButton ?",
        source="https://api.flutter.dev/flutter/material/TextButton-class.html",
    ),
    "FloatingActionButton": _lesson(
        intro="FAB est le bouton circulaire flottant, généralement via Scaffold.floatingActionButton.",
        analogy="Bouton + central pour créer un élément.",
        definition="Action principale contextuelle d'un écran.",
        definitions=[
            {"term": "floatingActionButton", "definition": "Slot du Scaffold."},
            {"term": "floatingActionButtonLocation", "definition": "Position (endFloat, center)."},
            {"term": "mini", "definition": "Variante FAB plus petite."},
        ],
        explanation="Une action claire : ajouter, composer. Icons.add standard.",
        code=(
            "Scaffold(\n"
            "  floatingActionButton: FloatingActionButton(\n"
            "    onPressed: () {},\n"
            "    child: const Icon(Icons.add),\n"
            "  ),\n"
            "  body: const Center(child: Text('Liste')),\n"
            ")"
        ),
        extra_code="floatingActionButtonLocation: FloatingActionButtonLocation.centerFloat",
        lines=[
            ("floatingActionButton:", "Propriété Scaffold."),
            ("Icons.add", "Action création."),
            ("onPressed:", "Obligatoire sauf null."),
            ("FloatingActionButtonLocation", "Ancrage à l'écran."),
        ],
        errors=["FAB sans action claire", "Plusieurs FAB", "Cache contenu important", "onPressed null oublié intention"],
        practices=["Une action dominante", "Icône universelle", "Hero si navigation", "extended FAB pour label"],
        question="Où place-t-on généralement un FAB ?",
        source="https://api.flutter.dev/flutter/material/FloatingActionButton-class.html",
    ),
    "ListView": _lesson(
        intro="ListView affiche une liste scrollable verticale (ou horizontale) d'enfants.",
        analogy="Fil d'actualité défilable.",
        definition="ScrollView avec enfants widgets ; builder pour longues listes.",
        definitions=[
            {"term": "ListView.builder", "definition": "Construit les items à la demande."},
            {"term": "ListTile", "definition": "Ligne standard titre/sous-titre/leading."},
            {"term": "itemCount", "definition": "Nombre d'éléments en builder."},
        ],
        explanation="ListView(children: [...]) OK court ; builder pour centaines d'items.",
        code=(
            "ListView.builder(\n"
            "  itemCount: 5,\n"
            "  itemBuilder: (context, index) => ListTile(\n"
            "    leading: const Icon(Icons.book),\n"
            "    title: Text('Leçon ${index + 1}'),\n"
            "  ),\n"
            ")"
        ),
        extra_code="ListView(children: [ListTile(title: Text('A')), ListTile(title: Text('B'))])",
        lines=[
            ("ListView.builder", "Lazy building."),
            ("itemBuilder: (context, index)", "Factory par index."),
            ("ListTile", "Ligne Material."),
            ("itemCount: 5", "Limite explicite."),
        ],
        errors=["Dans Column sans Expanded", "index hors limites", "shrinkWrap mal compris", "Pas de clés stables"],
        practices=["builder pour perf", "Expanded dans Column", "ListTile cohérent", "Séparateurs Divider"],
        question="Pourquoi ListView.builder est-il recommandé ?",
        source="https://api.flutter.dev/flutter/widgets/ListView-class.html",
    ),
    "GridView": _lesson(
        intro="GridView arrange les enfants en grille scrollable.",
        analogy="Damier de cartes produits.",
        definition="Grille via count, extent ou builder.",
        definitions=[
            {"term": "crossAxisCount", "definition": "Nombre de colonnes (count)."},
            {"term": "childAspectRatio", "definition": "Ratio largeur/hauteur cellule."},
            {"term": "GridView.builder", "definition": "Grille lazy comme ListView."},
        ],
        explanation="GridView.count(crossAxisCount: 2) classique pour catalogues.",
        code=(
            "GridView.count(\n"
            "  crossAxisCount: 2,\n"
            "  padding: const EdgeInsets.all(8),\n"
            "  children: List.generate(4, (i) => Card(child: Center(child: Text('Cours $i')))),\n"
            ")"
        ),
        extra_code="GridView.builder(gridDelegate: SliverGridDelegateWithFixedCrossAxisCount(crossAxisCount: 3), itemBuilder: ...)",
        lines=[
            ("crossAxisCount: 2", "Deux colonnes."),
            ("padding:", "Marge intérieure grille."),
            ("Card(child:", "Cellule visuelle."),
            ("List.generate", "Données de démo."),
        ],
        errors=["Trop d'enfants lourds sans builder", "aspectRatio cassé", "Pas de scroll parent", "Spacing négligé"],
        practices=["builder grandes grilles", "mainAxisSpacing/crossAxisSpacing", "Images optimisées", "Responsive crossAxisCount"],
        question="Quel paramètre fixe le nombre de colonnes ?",
        source="https://api.flutter.dev/flutter/widgets/GridView-class.html",
    ),
    "Card": _lesson(
        intro="Card est une surface Material légèrement surélevée pour grouper une information.",
        analogy="Fiche posée sur un bureau.",
        definition="Material avec elevation + shape ; child souvent ListTile ou Column.",
        definitions=[
            {"term": "elevation", "definition": "Ombre Material (doublon avec surfaceTint)."},
            {"term": "margin", "definition": "Espace autour de la Card."},
            {"term": "InkWell", "definition": "Ripple si Card cliquable."},
        ],
        explanation="Card(child: ListTile(...)) pattern leçon/examen.",
        code="Card(margin: const EdgeInsets.all(8), child: ListTile(title: Text('POO'), subtitle: Text('Module 6'), trailing: Icon(Icons.chevron_right)))",
        extra_code="Card(child: Padding(padding: EdgeInsets.all(16), child: Text('Contenu libre')))",
        lines=[
            ("Card(", "Surface groupée."),
            ("margin:", "Sépare les cartes."),
            ("ListTile", "Structure titre/sous-titre."),
            ("trailing: Icon", "Indicateur navigation."),
        ],
        errors=["Cards imbriquées excessives", "Pas de tap target clair", "Elevation partout", "Texte sans padding"],
        practices=["Une idée par Card", "InkWell pour clic", "margin uniforme", "Cohérence listes"],
        question="À quoi sert une Card ?",
        source="https://api.flutter.dev/flutter/material/Card-class.html",
    ),
    "AppBar": _lesson(
        intro="AppBar est la barre supérieure Material d'un Scaffold : titre, leading, actions.",
        analogy="Enseigne et boutons utilitaires en haut de page.",
        definition="PreferredSizeWidget pour la zone top.",
        definitions=[
            {"term": "title", "definition": "Widget titre (souvent Text)."},
            {"term": "actions", "definition": "Liste d'IconButton à droite."},
            {"term": "leading", "definition": "Souvent retour ou menu Drawer."},
        ],
        explanation="Scaffold(appBar: AppBar(...)). automaticallyImplyLeading gère le back.",
        code=(
            "AppBar(\n"
            "  title: const Text('Widgets fondamentaux'),\n"
            "  actions: [\n"
            "    IconButton(onPressed: () {}, icon: const Icon(Icons.search)),\n"
            "    IconButton(onPressed: () {}, icon: const Icon(Icons.more_vert)),\n"
            "  ],\n"
            ")"
        ),
        extra_code="AppBar(leading: IconButton(icon: Icon(Icons.menu), onPressed: () {}), title: Text('Menu'))",
        lines=[
            ("title:", "Libellé écran."),
            ("actions:", "Boutons droite."),
            ("IconButton", "Action compacte."),
            ("Scaffold appBar:", "Emplacement standard."),
        ],
        errors=["Titre trop long overflow", "Trop d'actions", "Oublier backgroundColor/theme", "Double AppBar"],
        practices=["Titre court", "2–3 actions max", "Theme appBarTheme", "centerTitle selon plateforme"],
        question="Où branche-t-on AppBar dans Scaffold ?",
        source="https://api.flutter.dev/flutter/material/AppBar-class.html",
    ),
    # ─── Module 10 : Mise en page et design ────────────────────────────────────
    "Alignement": _lesson(
        intro="L'alignement positionne un enfant dans la boîte parente via Alignment ou Align.",
        analogy="Placer un objet en haut à gauche d'une étagère plutôt qu'au centre.",
        definition="Align(alignment: Alignment.*, child: ...) contrôle la position relative.",
        definitions=[
            {"term": "Alignment", "definition": "Coordonnées -1..1 (topLeft, center, bottomRight)."},
            {"term": "Align", "definition": "Widget qui positionne son enfant selon alignment."},
            {"term": "Center", "definition": "Cas particulier Alignment.center."},
        ],
        explanation="Alignment.topRight place l'enfant près du coin supérieur droit de l'espace disponible.",
        code="Align(alignment: Alignment.bottomCenter, child: ElevatedButton(onPressed: () {}, child: Text('Bas')))",
        extra_code="Container(color: Colors.grey.shade200, child: Align(alignment: Alignment.topLeft, child: Text('Coin')))",
        lines=[
            ("Align(alignment:", "Widget de positionnement."),
            ("Alignment.bottomCenter", "Bas, centré horizontalement."),
            ("child:", "Widget déplacé, pas étiré par défaut."),
            ("Center vs Align", "Center = center only."),
        ],
        errors=["Align sans parent avec taille définie", "Confondre avec MainAxisAlignment", "Enfant trop grand overflow", "Multiplier Align inutiles"],
        practices=["Center pour cas simples", "Align pour coins précis", "Stack + Positioned pour overlays", "Tester rotations"],
        question="Quel widget centre parfaitement un enfant ?",
        source="https://docs.flutter.dev/ui/layout",
    ),
    "Espacement": _lesson(
        intro="L'espacement structure visuellement l'UI : Padding, SizedBox, gaps dans Flex, Divider.",
        analogy="Respiration entre meubles pour une pièce agréable.",
        definition="Distances cohérentes entre composants (système 8pt).",
        definitions=[
            {"term": "Gap", "definition": "SizedBox ou mainAxis spacing entre items."},
            {"term": "Divider", "definition": "Séparateur horizontal/vertical."},
            {"term": "Spacer", "definition": "Pousse les éléments aux extrémités."},
        ],
        explanation="Évite l'entassement ; même module 10 que widgets module 9 mais focus design system.",
        code="Column(children: [Text('Titre'), SizedBox(height: 16), Text('Corps'), Divider(), SizedBox(height: 8), Text('Pied')])",
        extra_code="Wrap(spacing: 8, runSpacing: 8, children: chips)",
        lines=[
            ("SizedBox(height: 16)", "Espace vertical fixe."),
            ("Divider()", "Séparation visuelle."),
            ("spacing: 8", "Dans Wrap/Flex gaps."),
            ("Column", "Contexte vertical courant."),
        ],
        errors=["Tout collé sans hiérarchie", "Espaces aléatoires 7/13/19", "Padding + margin doublés", "Ignorer densité écran"],
        practices=["Grille 8px", "Tokens réutilisables", "Divider avec indent", "Cohérence listes/cartes"],
        question="Cite 2 widgets d'espacement.",
        source="https://docs.flutter.dev/ui/layout",
    ),
    "Dimensions": _lesson(
        intro="width, height, MediaQuery et constraints définissent la taille des widgets à l'écran.",
        analogy="Mesurer un tableau avant de le percer au mur.",
        definition="Dimensions = résultat du jeu parent constraints ↔ enfant size.",
        definitions=[
            {"term": "MediaQuery", "definition": "Taille écran, padding, text scale."},
            {"term": "SizedBox", "definition": "Tailles explicites simples."},
            {"term": "LayoutBuilder", "definition": "Rebuild selon contraintes parent."},
        ],
        explanation="Tailles 100% fixes partout → mauvaise adaptation tablette. Préfère flex et pourcentages logiques.",
        code="SizedBox(width: double.infinity, child: ElevatedButton(onPressed: () {}, child: Text('Pleine largeur')))",
        extra_code="final w = MediaQuery.of(context).size.width; // responsive",
        lines=[
            ("width: double.infinity", "Étire au max horizontal."),
            ("SizedBox", "Hauteur/largeur explicites."),
            ("MediaQuery.of(context)", "Lecture taille fenêtre."),
            ("constraints", "Limites min/max imposées."),
        ],
        errors=["Pixels fixes sur tous devices", "Overflow horizontal", "Ignorer textScaleFactor", "double.infinity hors Flex"],
        practices=["Expanded/Flexible", "LayoutBuilder breakpoints", "Tester tablette", "min sizes accessibles"],
        question="Pourquoi les tailles fixes excessives sont risquées ?",
        source="https://docs.flutter.dev/ui/layout",
    ),
    "Marges": _lesson(
        intro="La marge est l'espace extérieur autour d'un widget, avant le padding du voisin.",
        analogy="Distance entre deux cadres accrochés au mur.",
        definition="Margin via Container.margin ou Margins sur parents (Card.margin).",
        definitions=[
            {"term": "margin", "definition": "Espace outside border box."},
            {"term": "padding", "definition": "Espace inside border box."},
            {"term": "EdgeInsets", "definition": "Décrit les quatre côtés."},
        ],
        explanation="Container(margin: EdgeInsets.all(8)) espace les cartes. Ne double pas avec padding parent inutile.",
        code="Card(margin: const EdgeInsets.symmetric(horizontal: 16, vertical: 6), child: ListTile(title: Text('Leçon')))",
        extra_code="Container(margin: EdgeInsets.only(bottom: 12), child: Text('Bloc'))",
        lines=[
            ("Card(margin:", "Espace entre cartes."),
            ("EdgeInsets.symmetric", "H/V symétriques."),
            ("only(bottom: 12)", "Marge bas seule."),
            ("vs padding", "Extérieur du widget."),
        ],
        errors=["Confondre margin/padding", "Marges incohérentes", "Container uniquement pour margin", "Margin négatif abusif"],
        practices=["Convention liste 8/16", "Card.margin standard", "Padding widget si intérieur seulement", "Schéma boîte CSS"],
        question="Différence marge / padding ?",
        source="https://api.flutter.dev/flutter/widgets/Container-class.html",
    ),
    "Contraintes": _lesson(
        intro="Flutter layout : le parent impose des BoxConstraints (min/max w/h) à l'enfant qui choisit sa taille dedans.",
        analogy="Cadre photo imposant max 10×15 cm à l'image.",
        definition="Contraintes = règles min/max transmises descendant.",
        definitions=[
            {"term": "BoxConstraints", "definition": "minWidth, maxWidth, minHeight, maxHeight."},
            {"term": "tight", "definition": "min == max → taille forcée."},
            {"term": "loose", "definition": "Enfant peut être plus petit que max."},
        ],
        explanation="docs.flutter.dev/ui/layout/constraints : 80% overflows compris ici. Expanded force flex tight.",
        code="// Parent impose maxWidth; enfant Text choisit largeur intrinsèque ou Expanded remplit.",
        extra_code="Row(children: [Expanded(child: Text('Long'))]) // Expanded reçoit contraintes flex",
        lines=[
            ("BoxConstraints", "Message parent → enfant."),
            ("Expanded", "Force prise d'espace flex."),
            ("RenderFlex overflow", "Enfant trop large pour contraintes."),
            ("loose vs tight", "Flexibilité de taille."),
        ],
        errors=["Expanded hors Row/Column", "Infinite width dans Row", "Ignorer message d'erreur jaune", "Contraintes contradictoires"],
        practices=["Lire l'erreur RenderFlex", "Expanded pour textes", "Unbounded height ListView", "Article constraints officiel"],
        question="Qui envoie les contraintes : parent ou enfant ?",
        source="https://docs.flutter.dev/ui/layout/constraints",
    ),
    "Expanded": _lesson(
        intro="Expanded (flex tight) force un enfant de Row/Column/Flex à occuper l'espace restant sur l'axe principal.",
        analogy="Élastique tendu qui remplit tout le vide sur l'étagère.",
        definition="flex défaut 1 ; FlexFit.tight → doit remplir la part.",
        definitions=[
            {"term": "flex", "definition": "Pondération entre plusieurs Expanded."},
            {"term": "FlexFit.tight", "definition": "Forcer la taille maximale allouée."},
            {"term": "Row/Column", "definition": "Parents Flex obligatoires."},
        ],
        explanation="Row(children: [Icon(...), Expanded(child: Text(long))]) évite overflow.",
        code="Row(children: [Icon(Icons.menu), Expanded(child: Text('Titre de module très long pour examen Flutter'))])",
        extra_code="Row(children: [Expanded(flex: 2, child: Text('2/3')), Expanded(child: Text('1/3'))])",
        lines=[
            ("Expanded(child:", "Doit être dans Flex."),
            ("Text long", "Utilise largeur restante."),
            ("flex: 2", "Double part vs flex 1."),
            ("Icon menu", "Taille intrinsèque fixe."),
        ],
        errors=["Expanded hors Flex", "Plusieurs Expanded sans comprendre flex", "Expanded + SizedBox width", "Nested scroll issues"],
        practices=["Texte variable → Expanded", "flex pour colonnes proportionnelles", "Flexible si pas besoin tight", "Test overflow"],
        question="Expanded peut-il vivre hors d'une Row/Column ?",
        source="https://api.flutter.dev/flutter/widgets/Expanded-class.html",
    ),
    "Flexible": _lesson(
        intro="Flexible permet à un enfant Flex de partager l'espace sans être forcé à tout remplir (fit loose).",
        analogy="Élastique qui peut rester détendu si l'enfant est petit.",
        definition="Expanded est un Flexible avec FlexFit.tight.",
        definitions=[
            {"term": "Flexible", "definition": "Enfant flex avec fit configurable."},
            {"term": "FlexFit.loose", "definition": "Taille enfant ≤ espace alloué."},
            {"term": "FlexFit.tight", "definition": "Même comportement qu'Expanded."},
        ],
        explanation="Utilise Flexible quand le contenu peut être plus petit que la part flex.",
        code="Row(children: [Flexible(child: Text('Résumé')), Text('100%')])",
        extra_code="Flexible(fit: FlexFit.tight, child: Text('Comme Expanded'))",
        lines=[
            ("Flexible(child:", "Partage espace Flex."),
            ("FlexFit.loose", "Défaut Flexible."),
            ("Expanded", "Raccourci tight."),
            ("Row", "Parent Flex horizontal."),
        ],
        errors=["Confondre Flexible et Expanded", "flex 0 oublié", "Flexible dans non-Flex", "Attendre wrap automatique"],
        practices=["Expanded = remplir", "Flexible = optionnel", "Documente choix", "Tests contenus courts/longs"],
        question="Quelle est la différence Expanded / Flexible ?",
        source="https://api.flutter.dev/flutter/widgets/Flexible-class.html",
    ),
    "MainAxisAlignment": _lesson(
        intro="MainAxisAlignment répartit les enfants le long de l'axe principal du Flex (horizontal en Row).",
        analogy="Répartir des livres : collés à gauche, centrés, ou espacés.",
        definition="Enum : start, end, center, spaceBetween, spaceAround, spaceEvenly.",
        definitions=[
            {"term": "main axis", "definition": "Horizontal Row, vertical Column."},
            {"term": "spaceBetween", "definition": "Premier au début, dernier à la fin, vide entre."},
            {"term": "spaceEvenly", "definition": "Espaces égaux partout."},
        ],
        explanation="Barre d'outils : spaceBetween pour titre gauche / actions droite.",
        code="Row(mainAxisAlignment: MainAxisAlignment.spaceBetween, children: [Text('Module 10'), Icon(Icons.settings)])",
        extra_code="Column(mainAxisAlignment: MainAxisAlignment.center, children: [CircularProgressIndicator(), SizedBox(height: 8), Text('Chargement')])",
        lines=[
            ("mainAxisAlignment:", "Sur axe principal du Flex."),
            ("spaceBetween", "Extrémités + vide milieu."),
            ("Row", "Axe principal = horizontal."),
            ("Column center", "Centre verticalement le groupe."),
        ],
        errors=["Confondre main vs cross", "spaceBetween avec un seul enfant", "Attendre wrap", "Oublier Expanded alternative"],
        practices=["spaceBetween barres", "center splash screens", "Combine cross alignment", "Maquette papier d'abord"],
        question="Quel MainAxisAlignment colle aux extrémités ?",
        source="https://docs.flutter.dev/ui/layout",
    ),
    "CrossAxisAlignment": _lesson(
        intro="CrossAxisAlignment aligne les enfants sur l'axe transversal du Flex (vertical dans Row).",
        analogy="Aligner des objets de hauteurs différentes sur le haut de l'étagère.",
        definition="start, end, center, stretch, baseline.",
        definitions=[
            {"term": "cross axis", "definition": "Perpendiculaire à main dans Flex."},
            {"term": "stretch", "definition": "Étire enfants sur cross axis."},
            {"term": "baseline", "definition": "Aligne textes sur ligne de base."},
        ],
        explanation="Column : crossAxis stretch → boutons pleine largeur.",
        code="Row(crossAxisAlignment: CrossAxisAlignment.start, children: [Icon(Icons.info), Text('Texte\nsur deux lignes')])",
        extra_code="Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [ElevatedButton(onPressed: () {}, child: Text('OK'))])",
        lines=[
            ("crossAxisAlignment: start", "Haut en Row."),
            ("Icon + Text multiline", "Hauteurs différentes."),
            ("stretch en Column", "Largeur max bouton."),
            ("baseline", "Pour textes alignés."),
        ],
        errors=["center par défaut mal choisi", "baseline sans Text", "stretch oublié pour boutons", "Confondre avec Align"],
        practices=["start pour listes icône+texte", "stretch formulaires", "center titres", "Tester RTL"],
        question="Dans une Column, l'axe cross est-il horizontal ?",
        source="https://docs.flutter.dev/ui/layout",
    ),
    "BoxDecoration": _lesson(
        intro="BoxDecoration peint la boîte : couleur, gradient, bordure, rayon, ombre, image.",
        analogy="Peinture et cadre décoratif d'une boîte cadeau.",
        definition="Utilisé dans Container.decoration ou DecoratedBox.",
        definitions=[
            {"term": "borderRadius", "definition": "Coins arrondis BorderRadius."},
            {"term": "boxShadow", "definition": "Liste d'ombres portées."},
            {"term": "gradient", "definition": "LinearGradient / RadialGradient."},
        ],
        explanation="Ne combine pas Container.color avec decoration incompatible — une seule decoration.",
        code=(
            "Container(\n"
            "  decoration: BoxDecoration(\n"
            "    color: Colors.white,\n"
            "    borderRadius: BorderRadius.circular(16),\n"
            "    boxShadow: [BoxShadow(color: Colors.black26, blurRadius: 8, offset: Offset(0, 4))],\n"
            "  ),\n"
            "  padding: const EdgeInsets.all(16),\n"
            "  child: const Text('Carte leçon'),\n"
            ")"
        ),
        extra_code="BoxDecoration(gradient: LinearGradient(colors: [Colors.indigo, Colors.purple]))",
        lines=[
            ("BoxDecoration(", "Décoration complète."),
            ("borderRadius:", "Coins 16px."),
            ("boxShadow:", "Profondeur visuelle."),
            ("padding après decoration", "Contenu intérieur."),
        ],
        errors=["color Container + decoration", "Ombres excessives", "borderRadius sans clip children", "Gradient performance"],
        practices=["Design system tokens", "Ombres légères", "borderRadius cohérent", "DecoratedBox si pas margin"],
        question="Que permet BoxDecoration ?",
        source="https://api.flutter.dev/flutter/painting/BoxDecoration-class.html",
    ),
    "Bordures": _lesson(
        intro="Les bordures encadrent un widget via Border, Border.all, BorderSide dans BoxDecoration.",
        analogy="Contour d'un cadre photo.",
        definition="border: Border.all(color, width) autour de la boîte.",
        definitions=[
            {"term": "Border.all", "definition": "Même épaisseur/couleur partout."},
            {"term": "BorderSide", "definition": "Un côté personnalisé."},
            {"term": "OutlineInputBorder", "definition": "Bordures champs texte (forms)."},
        ],
        explanation="1px gris suffit souvent. Contraste accessible.",
        code="Container(decoration: BoxDecoration(border: Border.all(color: Colors.grey.shade400, width: 1), borderRadius: BorderRadius.circular(8)), child: Padding(padding: EdgeInsets.all(12), child: Text('Encadré')))",
        extra_code="Border(top: BorderSide(color: Colors.divider, width: 1)) // séparateur custom",
        lines=[
            ("Border.all", "Bordure uniforme."),
            ("width: 1", "Épaisseur fine standard."),
            ("borderRadius: 8", "Coins arrondis + bordure."),
            ("Colors.grey.shade400", "Couleur neutre."),
        ],
        errors=["Bordures 4px lourdes", "Contraste faible", "Oublier radius clip", "Double bordure Card+Container"],
        practices=["1 logical pixel", "Couleur thème outline", "Combine radius", "Outline pour inputs"],
        question="Comment ajouter une bordure grise à un Container ?",
        source="https://api.flutter.dev/flutter/painting/Border-class.html",
    ),
    "Couleurs": _lesson(
        intro="Flutter fournit Colors.*, Color(0xAARRGGBB) et ColorScheme via Theme pour une UI cohénte.",
        analogy="Palette de marque : primaire, secondaire, surface, erreur.",
        definition="Couleurs sémantiques plutôt que hex dispersés.",
        definitions=[
            {"term": "ColorScheme", "definition": "primary, onPrimary, surface, error…"},
            {"term": "ThemeData", "definition": "Agrège couleurs et typographie."},
            {"term": "opacity / withOpacity", "definition": "Transparence (préfère withValues)."},
        ],
        explanation="Theme.of(context).colorScheme.primary plutôt que Colors.blue partout.",
        code="Builder(builder: (context) { final cs = Theme.of(context).colorScheme; return Container(color: cs.primaryContainer, child: Text('Thème', style: TextStyle(color: cs.onPrimaryContainer))); })",
        extra_code="MaterialApp(theme: ThemeData(colorSchemeSeed: Colors.teal), ...)",
        lines=[
            ("colorSchemeSeed", "Génère palette Material 3."),
            ("primaryContainer", "Rôle sémantique."),
            ("onPrimaryContainer", "Texte lisible sur fond."),
            ("Theme.of(context)", "Accès via BuildContext."),
        ],
        errors=["Hardcode couleurs partout", "Contraste WCAG ignoré", "withOpacity deprec patterns", "Dark mode oublié"],
        practices=["ThemeData central", "colorSchemeSeed", "Tester dark/light", "Tokens nommés"],
        question="Pourquoi centraliser les couleurs dans un Theme ?",
        source="https://api.flutter.dev/flutter/material/Colors-class.html",
    ),
    "Images et icônes": _lesson(
        intro="Combiner Image (contenu riche) et Icon (actions compactes) structure une UI lisible.",
        analogy="Signalétique aéroport : pictos pour directions, photos pour affiches.",
        definition="Icon = glyphs vectoriels ; Image = bitmap assets/réseau.",
        definitions=[
            {"term": "leading/trailing", "definition": "Slots ListTile pour icône/image."},
            {"term": "CircleAvatar", "definition": "Image ou initiale ronde."},
            {"term": "AssetImage", "definition": "Provider pour DecorationImage."},
        ],
        explanation="Liste : ListTile(leading: Icon(...)). Bannière : Image.asset cover.",
        code="ListTile(leading: const Icon(Icons.play_circle), title: const Text('Vidéo'), trailing: Image.asset('assets/badge.png', width: 32))",
        extra_code="CircleAvatar(backgroundImage: NetworkImage('https://example.com/avatar.png'))",
        lines=[
            ("leading: Icon", "Action/état compact."),
            ("Image.asset width 32", "Petit visuel trailing."),
            ("ListTile", "Composition standard."),
            ("CircleAvatar", "Portrait utilisateur."),
        ],
        errors=["Images lourdes non redimensionnées", "Icônes sans sens", "Pas de sémantique", "Mélange styles icône"],
        practices=["Icon actions UI", "Image contenu/media", "Semantics labels", "Assets optimisés webp"],
        question="Quand utiliser Icon plutôt qu'Image ?",
        source="https://docs.flutter.dev/ui",
    ),
}