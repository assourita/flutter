"""
Contenu pédagogique enrichi — modules 1 à 5 (examen 14 déc. 2026).

Références officielles : https://dart.dev et https://docs.flutter.dev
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
    code_output: str | None = None,
    extra_output: str | None = None,
    commentary: str | None = None,
    extra_commentary: str | None = None,
    why: str | None = None,
    extra_why: str | None = None,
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
    if code_output is not None:
        entry["code_output"] = code_output
    if extra_output is not None:
        entry["extra_output"] = extra_output
    if commentary is not None:
        entry["commentary"] = commentary
    if extra_commentary is not None:
        entry["extra_commentary"] = extra_commentary
    if why is not None:
        entry["why"] = why
    if extra_why is not None:
        entry["extra_why"] = extra_why
    return entry


ENRICHED: dict[str, dict] = {}

# ─── Module 1 : Introduction à la programmation ─────────────────────────────

ENRICHED["Qu'est-ce que la programmation ?"] = _lesson(
    intro=(
        "La programmation consiste à décrire, étape par étape, ce qu'un ordinateur doit faire "
        "pour résoudre un problème ou automatiser une tâche. Tu traduis une idée humaine en instructions "
        "sans ambiguïté, que la machine peut exécuter via un langage comme Dart. "
        "En Flutter Learning Studio, chaque leçon te rapproche de cette compétence centrale pour l'examen."
    ),
    analogy=(
        "C'est comme rédiger une notice pour un robot cuisinier : si tu oublies « mélanger » "
        "ou si tu mélanges « faire bouillir » et « égoutter », le plat échoue. "
        "L'ordinateur ne devine jamais ton intention."
    ),
    definition=(
        "La programmation est l'activité consistant à concevoir, écrire et tester des programmes "
        "(séquences d'instructions formelles) exécutables par un processeur."
    ),
    definitions=[
        {
            "term": "Programme",
            "definition": "Fichier ou ensemble de fichiers contenant du code source compilé ou interprété.",
        },
        {
            "term": "Algorithme",
            "definition": "Suite finie d'étapes déterministes menant à un résultat (tri, recherche, calcul).",
        },
        {
            "term": "Bogue (bug)",
            "definition": "Comportement incorrect dû à une erreur de logique ou de syntaxe dans le programme.",
        },
    ],
    explanation=(
        "Selon dart.dev, tout programme Dart démarre dans main() et enchaîne des déclarations "
        "(variables, fonctions) puis des instructions (affectations, appels). "
        "Programmer, c'est d'abord décomposer le problème : entrées, traitement, sortie. "
        "Ensuite tu choisis des structures de contrôle (if, boucles) et des types adaptés (String, int…). "
        "Tu valides en exécutant le code : la console ou l'émulateur te montre si ta logique est correcte. "
        "En préparation d'examen, entraîne-toi à expliquer un mini-programme en trois parties : "
        "données, décisions, affichage ou calcul final."
    ),
    code=(
        "void main() {\n"
        "  // Entrée : ce que l'on sait au départ\n"
        "  int notes = 2;\n"
        "  int pages = 10;\n"
        "\n"
        "  // Traitement : étapes précises, sans ambiguïté\n"
        "  int total = notes * pages;\n"
        "\n"
        "  // Sortie : résultat observable\n"
        "  print('Pages à réviser : $total');\n"
        "}\n"
    ),
    code_output="Pages à réviser : 20",
    commentary=(
        "On part de deux données (`notes = 2`, `pages = 10`), on calcule `total = notes * pages`, "
        "puis on affiche le résultat. La console montre « Pages à réviser : 20 ». "
        "L’ordinateur n’interprète pas ton intention : il exécute exactement ces étapes."
    ),
    extra_code=(
        "void main() {\n"
        "  int heures = 4;\n"
        "\n"
        "  // Décision : une seule branche s'exécute\n"
        "  if (heures >= 2) {\n"
        "    print('Objectif journalier atteint');\n"
        "  } else {\n"
        "    print('Ajoute une session de révision');\n"
        "  }\n"
        "}\n"
    ),
    extra_output="Objectif journalier atteint",
    extra_commentary=(
        "Une donnée (`heures = 4`), une décision (`if heures >= 2`), une sortie. "
        "Comme 4 ≥ 2, seule la première branche s’exécute : « Objectif journalier atteint ». "
        "L’autre `print` est dans le code, mais il n’est pas atteint."
    ),
    why=(
        "Pour rendre visible le schéma de toute programmation : "
        "entrée → traitement → sortie. Sans ça, « programmer » reste un mot vague."
    ),
    extra_why=(
        "Pour montrer qu’un programme peut aussi décider : "
        "tu dois prédire quelle branche s’exécute selon la valeur."
    ),
    lines=[
        ("void main()", "Point d’entrée : Dart démarre toujours ici."),
        ("int notes = 2;", "Donnée d’entrée : on fixe une valeur de départ."),
        ("int total = notes * pages;", "Traitement : calcul déterministe à partir des entrées."),
        ("print(...)", "Sortie : on observe le résultat dans la console."),
    ],
    errors=[
        "Croire que l'ordinateur « comprend » une consigne vague ou implicite.",
        "Écrire du code sans avoir clarifié les données d'entrée et le résultat attendu.",
        "Ne jamais exécuter le programme et supposer qu'il fonctionne.",
        "Confondre programmer (écrire la logique) et utiliser une application (cliquer dans une interface).",
    ],
    practices=[
        "Avant de coder, note sur papier : entrée → étapes → sortie.",
        "Teste chaque petite modification avec dart run ou le Code Lab.",
        "Relis les messages d'erreur du compilateur : ils indiquent souvent la ligne fautive.",
        "Explique ton programme à voix haute en 30 secondes (entraînement oral d'examen).",
    ],
    question=(
        "En une phrase, quelle est la différence entre un algorithme et un programme Dart ?"
    ),
    source="https://dart.dev/language",
)

ENRICHED["Qu'est-ce qu'un langage de programmation ?"] = _lesson(
    intro=(
        "Un langage de programmation est un vocabulaire et une grammaire formels pour exprimer des algorithmes "
        "de façon que la machine puisse les traiter. Contrairement au français naturel, chaque mot-clé et chaque "
        "symbole a une signification précise vérifiée par le compilateur ou l'interpréteur. "
        "Dart est le langage que tu utiliseras pour Flutter et pour tous les fondamentaux de ce parcours."
    ),
    analogy=(
        "Comme le français à l'école : orthographe (syntaxe), conjugaison (règles), et sens des mots (sémantique). "
        "Une faute de frappe en programmation bloque souvent toute l'exécution, comme une phrase incompréhensible."
    ),
    definition=(
        "Langage formel composé de règles syntaxiques et sémantiques permettant d'écrire des instructions "
        "exécutables par un ordinateur (directement ou après traduction en code machine)."
    ),
    definitions=[
        {"term": "Syntaxe", "definition": "Forme correcte des instructions (guillemets, points-virgules, accolades)."},
        {"term": "Sémantique", "definition": "Signification des instructions et effet à l'exécution."},
        {"term": "Compilateur / VM", "definition": "Dart compile vers bytecode exécuté par la Dart VM (JIT en dev, AOT en prod)."},
    ],
    explanation=(
        "Les langages se distinguent par le typage (statique pour Dart), le paradigme (Dart est orienté objet), "
        "et l'écosystème (pub.dev pour les packages). Dart offre null safety : les types non nullables ne "
        "peuvent pas recevoir null sans le suffixe ?. Les mots-clés comme void, final, class sont réservés. "
        "Le langage impose une structure : imports en tête, déclarations, puis main(). "
        "À l'examen, on peut te demander de nommer Dart comme langage client de Flutter, "
        "ou de citer un avantage : syntaxe claire, hot reload avec Flutter, multiplateforme. "
        "Lire dart.dev/language t'aide à aligner tes définitions sur la documentation officielle."
    ),
    code=(
        "// Commentaire : Dart est le langage de ce fichier.\n"
        "void main() {\n"
        "  // Instruction = instruction terminée par ;\n"
        "  print('Langage: Dart');\n"
        "}\n"
    ),
    code_output="Langage: Dart",
    commentary=(
        "Le fichier commence éventuellement par un commentaire, puis `void main()` "
        "(point d’entrée obligatoire). L’instruction `print('Langage: Dart');` "
        "est une phrase complète du langage : mot-clé d’appel + littéral + `;`. "
        "Résultat console : Langage: Dart."
    ),
    why=(
        "Pour montrer la forme minimale d’un programme Dart valide — "
        "la grammaire avant le « message » affiché."
    ),
    extra_code=(
        "void main() {\n"
        "  final message = 'Syntaxe valide';\n"
        "  print(message);\n"
        "  // print(message) // erreur : point-virgule manquant en Dart\n"
        "}\n"
    ),
    extra_output="Syntaxe valide",
    extra_commentary=(
        "On déclare `message`, on l’affiche, et un commentaire rappelle une faute classique : "
        "sans `;`, le compilateur refuse le fichier. "
        "Avec ce code-ci, seule la version correcte s’exécute → Syntaxe valide."
    ),
    extra_why=(
        "Pour ancrer qu’une erreur de forme n’est pas un détail : "
        "sans la syntaxe exacte, rien ne s’affiche."
    ),
    lines=[
        ("// ...", "Commentaire sur une ligne, ignoré à l'exécution."),
        ("void main()", "Mot-clé void + nom de fonction + parenthèses."),
        ("print('Langage: Dart');", "Appel de fonction avec littéral String entre quotes."),
    ],
    errors=[
        "Confondre langage (Dart) et environnement (VS Code, Android Studio).",
        "Penser qu'un langage de programmation accepte l'ambiguïté comme le langage parlé.",
        "Oublier que les majuscules comptent : String est un type, string n'existe pas.",
        "Mélanger les rôles : HTML/CSS ne sont pas le langage de la logique métier Flutter (c'est Dart).",
    ],
    practices=[
        "Consulte dart.dev/language pour les définitions officielles avant l'examen.",
        "Recopie des exemples minimaux pour mémoriser la syntaxe de base.",
        "Quand le compilateur signale une erreur, corrige une chose à la fois.",
        "Associe chaque mot-clé appris à un exemple concret (if, for, class…).",
    ],
    question=(
        "Cite deux propriétés de Dart mentionnées dans la documentation officielle "
        "(typage, null safety, OO, etc.)."
    ),
    source="https://dart.dev/language",
)

ENRICHED["Présentation de Dart"] = _lesson(
    intro=(
        "Dart est un langage de programmation moderne, développé par Google, optimisé pour construire "
        "des interfaces utilisateur réactives et des applications multiplateformes. "
        "Il combine une syntaxe lisible, un typage statique avec inférence, et la null safety. "
        "Dans ce cursus, Dart porte toute la logique avant même d'aborder les widgets Flutter."
    ),
    analogy=(
        "Dart est la langue maternelle du chantier Flutter : les widgets, les états et les animations "
        "sont tous décrits en Dart. Sans maîtriser la langue, tu ne peux pas lire le plan de construction."
    ),
    definition=(
        "Dart : langage orienté objet, typé statiquement, avec inférence de types, null safety, "
        "et support du code asynchrone (Future, async/await) pour les applications clientes."
    ),
    definitions=[
        {"term": "main()", "definition": "Fonction de plus haut niveau où commence l'exécution de l'application."},
        {"term": "Null safety", "definition": "Système de types où null est explicite (? ) et les non-nullables sont garantis."},
        {"term": "pub", "definition": "Gestionnaire de packages Dart (équivalent npm), configuré dans pubspec.yaml en Flutter."},
    ],
    explanation=(
        "Sur dart.dev, Dart est présenté comme adapté au mobile, au web et au desktop via Flutter ou Dart pure. "
        "Tu déclares des variables avec des types explicites (int age = 20;) ou var lorsque le type est évident. "
        "Les fonctions sont des citoyens de première classe : tu peux les passer en paramètre (callbacks Flutter). "
        "Le garbage collector gère la mémoire ; tu te concentres sur la logique. "
        "Pour l'examen du 14 décembre, retiens que Dart n'est pas un framework : c'est le langage. "
        "Un programme console Dart utilise print ; une app Flutter utilise runApp et des widgets, toujours en Dart."
    ),
    code=(
        "void main() {\n"
        "  final prenom = 'Awa';\n"
        "  final modules = 5;\n"
        "  print('Bonjour $prenom, module 1 / $modules terminé.');\n"
        "}\n"
    ),
    extra_code=(
        "int addition(int a, int b) => a + b;\n\n"
        "void main() {\n"
        "  print(addition(14, 2)); // 16 — rappel objectif examen\n"
        "}\n"
    ),
    lines=[
        ("final prenom = 'Awa';", "Variable final : une seule affectation, type String inféré."),
        ("final modules = 5;", "Type int inféré pour un entier littéral."),
        ("print('Bonjour $prenom...');", "Interpolation de chaîne avec $variable."),
    ],
    errors=[
        "Dire « j'utilise Flutter » pour désigner une boucle for écrite en Dart.",
        "Oublier que tout programme exécutable doit avoir une fonction main().",
        "Utiliser var sans initialisation là où le type ne peut pas être inféré.",
        "Ignorer les erreurs de null safety (affecter null à un String non nullable).",
    ],
    practices=[
        "Exécute un hello world Dart avant d'ouvrir un projet Flutter.",
        "Lis la section Variables et Built-in types sur dart.dev.",
        "Écris des fonctions courtes avec des noms en français ou anglais cohérents.",
        "Prépare une définition orale de Dart en 20 secondes sans lire tes notes.",
    ],
    question="Quelle fonction marque le point d'entrée d'un programme Dart ?",
    source="https://dart.dev/language",
)

ENRICHED["Présentation de Flutter"] = _lesson(
    intro=(
        "Flutter est un framework open source de Google pour créer des interfaces natives compilées "
        "à partir d'une seule base de code Dart. Il cible Android, iOS, web, Windows, macOS et Linux. "
        "L'UI est construite en composant des widgets déclaratifs qui décrivent ce à quoi l'écran doit ressembler. "
        "Pour l'examen, situe Flutter comme couche au-dessus du langage Dart."
    ),
    analogy=(
        "Si Dart est le langage parlé sur le chantier, Flutter est la boîte à outils et le catalogue de pièces "
        "(boutons, listes, app bars) que tu assemble pour bâtir l'interface visible par l'utilisateur."
    ),
    definition=(
        "Flutter : SDK/UI framework utilisant Dart, basé sur un moteur de rendu (Skia/Impeller) "
        "et un arbre de widgets immuables reconstruits lors des changements d'état."
    ),
    definitions=[
        {"term": "Widget", "definition": "Description immuable d'une partie de l'interface (Text, Row, Scaffold…)."},
        {"term": "runApp", "definition": "Attache le widget racine à l'écran et démarre la boucle Flutter."},
        {"term": "MaterialApp", "definition": "Widget racine typique suivant les guidelines Material Design."},
    ],
    explanation=(
        "docs.flutter.dev explique que tout est widget : mise en page, style, navigation. "
        "Tu décris l'UI comme une fonction de l'état : quand l'état change, Flutter reconstruit les widgets concernés. "
        "Le hot reload accélère le développement en rechargeant le code sans perdre l'état de l'app. "
        "flutter create génère un squelette avec lib/main.dart. "
        "pubspec.yaml déclare les dépendances (packages) et les assets. "
        "Au module 1, retiens la chaîne : Dart écrit la logique → Flutter fournit les composants visuels → "
        "l'émulateur ou l'appareil affiche le résultat après flutter run."
    ),
    code=(
        "import 'package:flutter/material.dart';\n\n"
        "void main() {\n"
        "  runApp(const MaterialApp(\n"
        "    home: Scaffold(\n"
        "      body: Center(child: Text('Bonjour Flutter')),\n"
        "    ),\n"
        "  ));\n"
        "}\n"
    ),
    extra_code=(
        "import 'package:flutter/material.dart';\n\n"
        "void main() {\n"
        "  runApp(MaterialApp(\n"
        "    home: Scaffold(\n"
        "      appBar: AppBar(title: const Text('Learning Studio')),\n"
        "      body: const Center(child: Text('Examen 14 déc. 2026')),\n"
        "    ),\n"
        "  ));\n"
        "}\n"
    ),
    lines=[
        ("import 'package:flutter/material.dart';", "Importe la bibliothèque Material (widgets standards)."),
        ("runApp(const MaterialApp(...))", "Lance l'application avec un widget racine const quand possible."),
        ("Scaffold", "Structure de page Material : barre d'app, corps, FAB optionnel."),
        ("Center(child: Text(...))", "Composition : widget parent centre son enfant Text."),
    ],
    errors=[
        "Oublier l'import material.dart avant d'utiliser Text ou Scaffold.",
        "Appeler runApp sans fournir de widget racine.",
        "Confondre Flutter (framework) avec le langage Dart.",
        "Modifier l'UI sans comprendre que les widgets sont immuables (il faut reconstruire).",
    ],
    practices=[
        "Commence chaque projet par un Scaffold minimal puis enrichis progressivement.",
        "Utilise const sur les widgets sans état pour optimiser les rebuilds.",
        "Lance flutter doctor après installation pour valider l'environnement.",
        "Lis la section « Building layouts » sur docs.flutter.dev pour la composition.",
    ],
    question="Quel widget attache l'arbre de widgets à l'écran au démarrage ?",
    source="https://docs.flutter.dev/ui",
)

ENRICHED["Différence entre Dart et Flutter"] = _lesson(
    intro=(
        "Dart et Flutter sont complémentaires mais ne remplissent pas le même rôle. "
        "Dart est le langage dans lequel tu écris variables, fonctions, classes et logique métier. "
        "Flutter est le framework qui fournit widgets, outils de build et rendu graphique, toujours en Dart. "
        "Cette distinction est l'une des questions les plus fréquentes à l'examen."
    ),
    analogy=(
        "Dart = le français utilisé pour rédiger. Flutter = une collection de modèles et de règles de mise en page "
        "pour produire un magazine (l'application). Tu rédiges en français ; le magazine n'est pas une langue."
    ),
    definition=(
        "Dart : langage de programmation. Flutter : framework/SDK UI multiplateforme écrit en et pour Dart."
    ),
    definitions=[
        {"term": "Langage", "definition": "Syntaxe + sémantique + bibliothèques standard (dart:core, dart:async…)."},
        {"term": "Framework", "definition": "Structure logicielle réutilisable imposant un style d'organisation (widgets Flutter)."},
        {"term": "SDK Flutter", "definition": "Inclut le moteur, les outils CLI (flutter, dart) et les bibliothèques Material/Cupertino."},
    ],
    explanation=(
        "Tu peux exécuter un script Dart console sans importer Flutter (dart run fichier.dart). "
        "Tu ne peux pas créer une application Flutter sans Dart : chaque widget est une classe Dart. "
        "Les concepts du module 2 à 5 (types, if, fonctions, List) sont du Dart pur, valables hors Flutter. "
        "runApp, StatelessWidget et setState relèvent de Flutter. "
        "À l'oral, formule : « J'écris du Dart ; j'utilise Flutter pour l'interface. » "
        "Le SDK Flutter embarque une version compatible du SDK Dart ; vérifie avec dart --version et flutter --version."
    ),
    code=(
        "// Programme Dart console (pas de Flutter)\n"
        "void main() {\n"
        "  const a = 7;\n"
        "  const b = 7;\n"
        "  print(a + b);\n"
        "}\n"
    ),
    extra_code=(
        "// Même logique métier, UI Flutter (extrait conceptuel)\n"
        "// import 'package:flutter/material.dart';\n"
        "// void main() => runApp(MaterialApp(home: Scaffold(\n"
        "//   body: Center(child: Text('${7 + 7}')),\n"
        "// )));\n"
        "void main() {\n"
        "  print('La somme affichée en Flutter utiliserait aussi 14');\n"
        "}\n"
    ),
    lines=[
        ("void main()", "Commun aux programmes Dart et aux apps Flutter."),
        ("print(a + b);", "API dart:core — disponible partout sans Flutter."),
        ("runApp / MaterialApp", "Spécifiques à Flutter — non utilisés en console pure."),
    ],
    errors=[
        "Répondre « Flutter » quand on demande le langage du if/else.",
        "Croire que Flutter peut fonctionner sans Dart.",
        "Importer flutter/material dans un exercice console du Code Lab si non requis.",
        "Attribuer à Flutter des types comme int ou String (ils appartiennent à Dart).",
    ],
    practices=[
        "Dans chaque exemple, identifie ce qui est Dart pur vs widget Flutter.",
        "Entraîne-toi à la question piège : langage vs framework en une phrase.",
        "Révise les modules 1–5 comme fondation Dart avant le module widgets.",
        "Note sur une fiche : Dart = logique, Flutter = UI + tooling.",
    ],
    question="Peut-on écrire et exécuter du Dart sans Flutter ? Justifie en une phrase.",
    source="https://dart.dev/language",
)

ENRICHED["Installation et environnement de développement"] = _lesson(
    intro=(
        "Un environnement de développement Flutter regroupe le SDK (Dart + outils Flutter), un éditeur "
        "(VS Code, Android Studio…) et une cible d'exécution (émulateur, navigateur ou appareil physique). "
        "Une installation correcte évite des heures perdues avant l'examen. "
        "La commande flutter doctor diagnostique les composants manquants ou mal configurés."
    ),
    analogy=(
        "Comme monter un atelier de menuiserie : scie (SDK), établi (IDE), pièce d'essai (émulateur). "
        "Sans l'un des trois, tu peux préparer le bois mais pas vérifier le meuble fini."
    ),
    definition=(
        "Environnement de développement Flutter : SDK Flutter/Dart + IDE + licences Android/outils plateforme + device de test."
    ),
    definitions=[
        {"term": "flutter doctor", "definition": "Commande listant l'état de l'installation et les actions correctives."},
        {"term": "PATH", "definition": "Variable système permettant d'invoquer flutter et dart depuis n'importe quel terminal."},
        {"term": "pubspec.yaml", "definition": "Fichier de métadonnées du projet Flutter/Dart (dépendances, version SDK)."},
    ],
    explanation=(
        "docs.flutter.dev/get-started décrit le téléchargement du SDK et l'ajout au PATH. "
        "flutter create mon_app crée l'arborescence lib/, test/, android/, ios/, etc. "
        "dart --version et flutter --version confirment les binaires accessibles. "
        "Pour Android, Android Studio fournit le SDK et les émulateurs ; accepte les licences avec flutter doctor --android-licenses. "
        "VS Code installe les extensions Dart et Flutter pour l'analyse, le formatage et le debug. "
        "Le Learning Studio peut exécuter du Dart console sans émulateur ; pour Flutter UI, un device est nécessaire."
    ),
    code=(
        "// Commandes typiques (à taper dans un terminal, pas dans un .dart) :\n"
        "// flutter doctor\n"
        "// flutter doctor -v\n"
        "// dart --version\n"
        "// flutter create learning_studio_demo\n"
        "// cd learning_studio_demo && flutter run\n"
        "void main() {\n"
        "  print('Après installation, ce script vérifie que Dart fonctionne.');\n"
        "}\n"
    ),
    extra_code=(
        "void main() {\n"
        "  final checklist = [\n"
        "    'SDK Flutter installé',\n"
        "    'PATH configuré',\n"
        "    'flutter doctor sans erreur bloquante',\n"
        "  ];\n"
        "  for (final item in checklist) {\n"
        "    print('- $item');\n"
        "  }\n"
        "}\n"
    ),
    lines=[
        ("flutter doctor", "Vérifie toolchain, IDE, devices connectés."),
        ("flutter create", "Génère un projet avec main.dart prêt à l'emploi."),
        ("flutter run", "Compile et déploie l'app sur le device sélectionné."),
    ],
    errors=[
        "Installer Flutter sans ajouter le dossier bin au PATH (commande introuvable).",
        "Ignorer les croix rouges de flutter doctor avant de coder.",
        "Lancer flutter run sans émulateur ou téléphone connecté.",
        "Mélanger les versions de SDK entre machines sans mettre à jour pubspec.yaml (sdk: constraint).",
    ],
    practices=[
        "Exécute flutter doctor après chaque mise à jour du SDK.",
        "Garde un projet « sandbox » pour tester les snippets du cours.",
        "Active le formatage à la sauvegarde (dart format) dans l'IDE.",
        "Documente ta version Flutter le jour de l'examen pour reproduire l'environnement.",
    ],
    question="À quoi sert la commande flutter doctor ?",
    source="https://docs.flutter.dev/get-started/install",
)

ENRICHED["Structure d'un programme Dart"] = _lesson(
    intro=(
        "Un fichier Dart organise le code en imports, déclarations de haut niveau (variables, fonctions, classes) "
        "et point d'entrée main(). La documentation officielle rappelle que chaque application a besoin de main(). "
        "Comprendre cette structure t'aide à lire lib/main.dart en Flutter et les exercices du Code Lab."
    ),
    analogy=(
        "Comme un dossier administratif : page de garde (imports), articles de loi (fonctions/classes), "
        "et la date d'entrée en vigueur (main qui lance tout)."
    ),
    definition=(
        "Structure classique : directives import/export, déclarations top-level, fonction main() void comme point d'entrée."
    ),
    definitions=[
        {"term": "Top-level", "definition": "Déclaration en dehors de toute classe ou fonction (visible dans le fichier)."},
        {"term": "import", "definition": "Rend les symboles d'une bibliothèque disponibles (dart:math, package:…)."},
        {"term": "library", "definition": "Unité de compilation ; un fichier .dart forme souvent une bibliothèque."},
    ],
    explanation=(
        "dart.dev/language précise : l'exécution commence dans main, optionnellement avec des arguments List<String>. "
        "Les fonctions peuvent être déclarées avant ou après main ; le compilateur résout les références. "
        "En Flutter, main() appelle généralement runApp après avoir configuré bindings ou plugins. "
        "Sépare la logique en fonctions nommées plutôt que tout empiler dans main. "
        "Les accolades délimitent les blocs ; l'indentation améliore la lisibilité mais n'est pas syntaxique. "
        "Pour l'examen, sois capable d'ordonner : import → helper → main → appels."
    ),
    code=(
        "import 'dart:math';\n\n"
        "double hypotenuse(double a, double b) {\n"
        "  return sqrt(a * a + b * b);\n"
        "}\n\n"
        "void main() {\n"
        "  print(hypotenuse(3, 4)); // 5.0\n"
        "}\n"
    ),
    extra_code=(
        "String saluer(String nom) => 'Bonjour, $nom';\n\n"
        "void main(List<String> args) {\n"
        "  final qui = args.isNotEmpty ? args.first : 'étudiant';\n"
        "  print(saluer(qui));\n"
        "}\n"
    ),
    lines=[
        ("import 'dart:math';", "Accès à sqrt depuis la bibliothèque standard."),
        ("double hypotenuse(...)", "Fonction top-level réutilisable."),
        ("void main() { ... }", "Point d'entrée ; corps entre accolades."),
        ("return sqrt(...);", "Renvoie un double compatible avec le type de retour."),
    ],
    errors=[
        "Oublier main() dans un programme autonome.",
        "Placer des instructions exécutables hors de toute fonction (hors top-level autorisé limité).",
        "Oublier le point-virgule après une instruction.",
        "Importer une bibliothèque sans utiliser de préfixe en cas de conflit de noms.",
    ],
    practices=[
        "Garde main() court : délègue aux fonctions et classes.",
        "Un fichier = une responsabilité claire quand le projet grandit.",
        "Utilise dart format pour un style cohérent.",
        "Lis lib/main.dart du projet Flutter généré par flutter create.",
    ],
    question="Dans quel ordre logique présentes-tu imports, fonctions utilitaires et main() ?",
    source="https://dart.dev/language",
)

ENRICHED["Première exécution"] = _lesson(
    intro=(
        "Exécuter un programme, c'est demander à la Dart VM (ou au moteur Flutter) de transformer ton code source "
        "en comportement observable : texte en console ou interface graphique. "
        "Pour le Dart console du parcours, la commande clé est dart run. "
        "Pour une application Flutter complète, tu utilises flutter run depuis la racine du projet."
    ),
    analogy=(
        "Écrire une recette ne suffit pas : il faut la cuisiner pour goûter le plat. "
        "L'exécution est la « cuisson » qui révèle si la logique est bonne."
    ),
    definition=(
        "Exécution : lancement du programme compilé/interprété produisant une sortie (stdout, UI) ou une erreur diagnostique."
    ),
    definitions=[
        {"term": "dart run", "definition": "Exécute un fichier Dart ou le point d'entrée d'un package défini dans pubspec."},
        {"term": "flutter run", "definition": "Build et déploie l'application Flutter sur le device cible avec hot reload."},
        {"term": "stderr", "definition": "Flux d'erreurs du programme (stack traces, messages du compilateur)."},
    ],
    explanation=(
        "dart run bin/mon_fichier.dart ou dart run depuis un package avec champ entrypoint. "
        "En cas d'erreur de syntaxe, le programme ne démarre pas : lis la première erreur affichée. "
        "Les exceptions à l'exécution (FormatException, etc.) affichent une stack trace pour localiser la ligne. "
        "Dans le Learning Studio, le Code Lab isole ton snippet : exécute après chaque modification. "
        "Flutter ajoute l'étape de build (Gradle/Xcode pour mobile) avant l'affichage. "
        "Pour l'examen pratique, habitue-toi à prédire la sortie console avant de lancer le programme."
    ),
    code=(
        "void main() {\n"
        "  print('Première exécution réussie');\n"
        "  print(2026 - 2012); // années jusqu'à l'examen\n"
        "}\n"
    ),
    extra_code=(
        "void main() {\n"
        "  try {\n"
        "    final n = int.parse('14');\n"
        "    print('Valeur parsée : $n');\n"
        "  } on FormatException catch (e) {\n"
        "    print('Erreur : $e');\n"
        "  }\n"
        "}\n"
    ),
    lines=[
        ("void main()", "Obligatoire pour démarrer l'exécution."),
        ("print('Première exécution réussie');", "Sortie standard — preuve visuelle du succès."),
        ("print(2026 - 2012);", "Évalue l'expression arithmétique puis affiche 14."),
    ],
    errors=[
        "Lire le code sans jamais l'exécuter avant l'examen.",
        "Ignorer stderr et ne corriger que la dernière ligne affichée.",
        "Confondre erreur de compilation et exception à l'exécution.",
        "Lancer flutter run hors du dossier contenant pubspec.yaml.",
    ],
    practices=[
        "Exécute dès le premier print() du module 1.",
        "Note la sortie attendue sur papier puis compare.",
        "En cas d'échec, corrige un problème à la fois.",
        "Utilise le hot reload Flutter seulement après avoir validé la logique Dart.",
    ],
    question="Quelle commande exécute un fichier Dart console depuis le terminal ?",
    source="https://dart.dev/tools/dart-run",
)

# ─── Module 2 : Variables et types de données ─────────────────────────────

ENRICHED["Déclaration des variables"] = _lesson(
    intro=(
        "Une variable est un nom associé à une valeur en mémoire. Dart est null-safe : par défaut, "
        "une variable de type String ne peut pas contenir null sans être déclarée String?. "
        "Tu peux préciser le type explicitement ou laisser Dart l'inférer avec var lorsque tu initialises."
    ),
    analogy=(
        "Une boîte étiquetée « score » contenant le nombre 16. L'étiquette est le nom, le contenu est la valeur ; "
        "le type indique quel genre d'objet la boîte peut recevoir."
    ),
    definition=(
        "Déclaration de variable : association nom/type/valeur respectant les règles d'initialisation "
        "et d'assignation de Dart (null safety, final, const)."
    ),
    definitions=[
        {"term": "Initialisation", "definition": "Première affectation obligatoire pour les types non-nullables avant lecture."},
        {"term": "Réassignation", "definition": "Changer la valeur d'une variable non-final après sa déclaration."},
        {"term": "Littéral", "definition": "Valeur écrite directement dans le code (42, 'texte', true)."},
    ],
    explanation=(
        "dart.dev/language/variables décrit String name = 'Bob'; et var name = 'Bob'; (inférence String). "
        "Après var title = 'Dart';, title = 12 provoque une erreur de type. "
        "Les variables non initialisées ne peuvent pas être lues. "
        "late permet un retard d'initialisation avec vérification runtime (à utiliser avec discernement). "
        "En examen, montre un exemple avec type explicite et un avec var. "
        "Dans Flutter, les champs de State sont souvent déclarés final ou avec un type explicite pour la clarté."
    ),
    code=(
        "void main() {\n"
        "  String module = 'Variables';\n"
        "  var ordre = 2;\n"
        "  int score = 15;\n"
        "  score = score + 1;\n"
        "  print('$module $ordre — note $score');\n"
        "}\n"
    ),
    extra_code=(
        "void main() {\n"
        "  String? commentaire; // nullable, peut rester null\n"
        "  commentaire ??= 'Révision avant examen';\n"
        "  print(commentaire);\n"
        "}\n"
    ),
    lines=[
        ("String module = 'Variables';", "Type explicite, non nullable, initialisé."),
        ("var ordre = 2;", "Inférence int à partir du littéral."),
        ("score = score + 1;", "Réassignation autorisée (pas final/const)."),
        ("String? commentaire;", "Suffixe ? autorise null pour ce type."),
    ],
    errors=[
        "Lire une variable locale avant de l'initialiser.",
        "Croire que var équivaut à dynamic (le type est fixé après la première affectation).",
        "Oublier que les champs de classe non-late doivent être initialisés.",
        "Utiliser un nom réservé (class, void) comme identifiant.",
    ],
    practices=[
        "Type explicite pour les API publiques et les champs de classe.",
        "var pour les variables locales quand le type est évident.",
        "Préfère des noms en camelCase (scoreFinal, userName).",
        "Initialise tôt pour profiter de l'analyse statique de l'IDE.",
    ],
    question="Quelle erreur se produit si tu déclares var x = 'a'; puis écris x = 1; ?",
    source="https://dart.dev/language/variables",
)

ENRICHED["String, int, double, bool, var"] = _lesson(
    intro=(
        "Dart fournit des types intégrés pour modéliser texte, nombres entiers, décimaux et vérité logique. "
        "String, int, double et bool sont les briques quotidiennes des exercices et des formulaires Flutter. "
        "var sert à déclarer une variable locale avec inférence de type au moment de l'initialisation. "
        "Maîtriser ces cinq notions couvre une grande partie des questions écrites du module 2."
    ),
    analogy=(
        "Comme les types de cellules dans un tableau : case texte, case nombre entier, case prix décimal, "
        "case oui/non, et var comme une étiquette auto qui s'adapte au premier contenu déposé."
    ),
    definition=(
        "Types scalaires fondamentaux : String (UTF-16), int (entiers arbitraires), double (IEEE-754 64-bit), "
        "bool (true/false uniquement), var (inférence statique au point d'initialisation)."
    ),
    definitions=[
        {"term": "String", "definition": "Séquence immuable de caractères ; littéraux '...' ou \"...\"."},
        {"term": "num", "definition": "Supertype de int et double ; utile pour accepter les deux."},
        {"term": "bool", "definition": "Type à deux valeurs, utilisé par les conditions et opérateurs logiques."},
    ],
    explanation=(
        "dart.dev/language/built-in-types liste ces types et leurs littéraux. "
        "int score = 16; double moyenne = 14.5; bool admis = score >= 10; String nom = 'Awa'; "
        "var titre = 'Flutter'; infère String. Les opérations / entre int peuvent produire double si l'un est double. "
        "Utilise ~/ pour la division entière. Les String supportent length, interpolation et méthodes like toUpperCase. "
        "bool ne convertit pas implicitement depuis int (pas de truthy 0/1 comme en C). "
        "En Flutter, Text(widget) prend une String ; Switch attend un bool."
    ),
    code=(
        "void main() {\n"
        "  String prenom = 'Moussa';\n"
        "  int modules = 5;\n"
        "  double moyenne = 13.5;\n"
        "  bool pret = moyenne >= 10.0;\n"
        "  var ville = 'Bamako';\n"
        "  print('$prenom, $modules modules, moyenne $moyenne, prêt: $pret, ville: $ville');\n"
        "}\n"
    ),
    extra_code=(
        "void main() {\n"
        "  num note = 14; // int assignable à num\n"
        "  note = 14.5;   // puis double\n"
        "  final ok = note is int;\n"
        "  print('int? $ok, valeur $note');\n"
        "}\n"
    ),
    lines=[
        ("String prenom = 'Moussa';", "Type texte explicite."),
        ("int modules = 5;", "Entier sans partie fractionnaire."),
        ("double moyenne = 13.5;", "Décimal 64-bit."),
        ("bool pret = moyenne >= 10.0;", "Expression de comparaison → bool."),
        ("var ville = 'Bamako';", "Inférence String pour variable locale."),
    ],
    errors=[
        "Affecter 16.5 à une variable int sans conversion.",
        "Utiliser 1 ou 0 à la place de true/false.",
        "Penser que var peut changer de type après réassignation.",
        "Comparer des String avec == sans normaliser casse/espaces si nécessaire métier.",
    ],
    practices=[
        "Choisis int pour compteurs et index, double pour mesures continues.",
        "Préfixe is/has/can pour les booléens (isReady, hasError).",
        "Utilise num seulement si int et double sont acceptables.",
        "Relis la doc built-in types avant l'épreuve écrite.",
    ],
    question="Quelle est la différence entre int et double en Dart ?",
    source="https://dart.dev/language/built-in-types",
)

ENRICHED["String"] = _lesson(
    intro=(
        "Le type String modélise du texte : noms, messages, identifiants affichés dans l'UI. "
        "En Dart, une String est un objet immuable de séquence UTF-16 ; elle est omniprésente "
        "dans print, les champs de formulaire et le widget Text en Flutter. "
        "Savoir la déclarer, l'interpoler et appeler ses méthodes de base est incontournable à l'examen."
    ),
    analogy=(
        "Comme une guirlande de caractères figée après fabrication : tu peux la lire, la copier "
        "en une nouvelle guirlande modifiée (toUpperCase), mais la bande originale ne change pas."
    ),
    definition=(
        "String : type intégré représentant une séquence finie de caractères Unicode, "
        "déclarée avec des littéraux entre quotes simples ou doubles."
    ),
    definitions=[
        {"term": "Littéral String", "definition": "Texte entre '...' ou \"...\" connu à l'écriture du code."},
        {"term": "Immuabilité", "definition": "Les méthodes String renvoient une nouvelle chaîne au lieu de modifier l'originale."},
        {"term": "UTF-16", "definition": "Encodage interne des String Dart pour les caractères (dont les émojis via paires)."},
    ],
    explanation=(
        "dart.dev/language/built-in-types documente String nom = 'Awa'; et les opérations courantes. "
        "length compte les unités de code ; isEmpty et isNotEmpty testent le contenu. "
        "toUpperCase(), trim() et split(' ') transforment ou découpent le texte. "
        "L'interpolation $variable et ${expression} évite les concaténations lourdes avec +. "
        "En Flutter, Text('Bonjour') attend une String ; les APIs réseau renvoient souvent du JSON "
        "à convertir en String pour l'affichage. Les String multilignes utilisent '''...'''."
    ),
    code=(
        "void main() {\n"
        "  String ville = 'Bamako';\n"
        "  final salutation = 'Bonjour $ville';\n"
        "  print(salutation);\n"
        "  print('Majuscules: ${ville.toUpperCase()}');\n"
        "  print('Caractères: ${ville.length}');\n"
        "}\n"
    ),
    extra_code=(
        "void main() {\n"
        "  const raw = '  dart.examen  ';\n"
        "  final propre = raw.trim();\n"
        "  final mots = propre.split('.');\n"
        "  print(mots);\n"
        "  print(mots.first); // 'dart'\n"
        "}\n"
    ),
    lines=[
        ("String ville = 'Bamako';", "Déclaration explicite avec littéral."),
        ("'Bonjour $ville'", "Interpolation simple d'une variable String."),
        ("ville.toUpperCase()", "Méthode renvoyant une nouvelle String."),
        ("ville.length", "Propriété : nombre d'unités UTF-16."),
        ("raw.trim()", "Retire les espaces en bordure."),
    ],
    errors=[
        "Oublier les guillemets autour du littéral (Bamako sans quotes est un identifiant).",
        "Confondre String (type avec S majuscule) et string (inexistant en Dart).",
        "Muter une const String en croyant modifier le original (il faut une nouvelle variable).",
        "Comparer des textes sensibles à la casse sans toLowerCase() ou compareTo normalisé.",
    ],
    practices=[
        "Utilise l'interpolation pour les messages utilisateur lisibles.",
        "Nomme les String métier clairement (userName, errorMessage).",
        "trim() systématique sur les saisies avant validation.",
        "Préfère des String const pour les libellés fixes dans les widgets.",
    ],
    question="Comment obtenir le nombre de caractères d'une String en Dart ?",
    source="https://dart.dev/language/built-in-types",
)

ENRICHED["int"] = _lesson(
    intro=(
        "Le type int représente les entiers : compteurs, index de liste, scores sans décimale. "
        "Dart propose des entiers arbitrairement grands (BigInt seulement si débordement théorie — "
        "en pratique int suffit pour indices et boucles). C'est le type par défaut des littéraux comme 42."
    ),
    analogy=(
        "Le nombre de copies d'un examen imprimé : tu peux en avoir 0, 17 ou 200, "
        "mais jamais 17,5 exemplaires entiers."
    ),
    definition=(
        "int : type numérique entier signé, sans partie fractionnaire, supportant les opérations arithmétiques standard."
    ),
    definitions=[
        {"term": "Littéral entier", "definition": "Nombre comme 0, -7, 1000 écrit sans point décimal."},
        {"term": "Division entière ~/", "definition": "Opérateur renvoyant le quotient tronqué entre entiers."},
        {"term": "num", "definition": "Supertype commun de int et double quand les deux sont acceptables."},
    ],
    explanation=(
        "dart.dev/language/built-in-types : int modules = 5; var compte = modules; infère int. "
        "Les opérations +, -, *, % fonctionnent ; / avec un double donne double, ~/ donne int. "
        "isEven, isOdd et abs sont utiles en exercices. Les for (var i = 0; i < n; i++) reposent sur int. "
        "List[index] exige un int ; ScoreBoard Flutter compte souvent en int. "
        "int.parse('14') convertit depuis String ; tryParse évite les exceptions sur saisie utilisateur."
    ),
    code=(
        "void main() {\n"
        "  int modulesLus = 3;\n"
        "  int bonus = 2;\n"
        "  final total = modulesLus + bonus;\n"
        "  print('Modules: $total');\n"
        "  print('Quotient 17~/5 = ${17 ~/ 5}');\n"
        "  print('Reste 17%5 = ${17 % 5}');\n"
        "}\n"
    ),
    extra_code=(
        "void main() {\n"
        "  final notes = <int>[12, 14, 16];\n"
        "  var somme = 0;\n"
        "  for (var i = 0; i < notes.length; i++) {\n"
        "    somme += notes[i];\n"
        "  }\n"
        "  print('Somme: $somme');\n"
        "}\n"
    ),
    lines=[
        ("int modulesLus = 3;", "Variable entière initialisée."),
        ("17 ~/ 5", "Division entière → 3."),
        ("17 % 5", "Modulo → reste 2."),
        ("for (var i = 0; i < notes.length; i++)", "Compteur int classique."),
        ("notes[i]", "Index int obligatoire sur List."),
    ],
    errors=[
        "Assigner 16.5 à une variable int sans conversion explicite.",
        "Utiliser / en attendant un int (préférer ~/).",
        "Indexer une liste avec un double ou une String.",
        "Parser une chaîne vide avec int.parse sans gestion d'erreur.",
    ],
    practices=[
        "Réserve int aux quantités discrètes (compteurs, rangs).",
        "Utilise ~/ et % ensemble pour décomposer division euclidienne.",
        "Vérifie les bornes d'index avant notes[i] en logique métier.",
        "Préfère for-in quand l'index n'est pas nécessaire.",
    ],
    question="Quelle est la différence entre / et ~/ entre deux int en Dart ?",
    source="https://dart.dev/language/built-in-types",
)

ENRICHED["double"] = _lesson(
    intro=(
        "double stocke les nombres à virgule flottante IEEE-754 64 bits : moyennes, pourcentages, "
        "coordonnées et tailles UI. Quand un calcul peut produire une décimale, double est le choix naturel "
        "après une division / ou pour les littéraux comme 3.14."
    ),
    analogy=(
        "La température affichée sur un thermomètre : 36,6 °C — une mesure continue, pas un entier."
    ),
    definition=(
        "double : type numérique représentant les nombres réels en virgule flottante double précision."
    ),
    definitions=[
        {"term": "Littéral double", "definition": "Nombre avec point décimal (19.99) ou notation scientifique (1.2e3)."},
        {"term": "toStringAsFixed", "definition": "Méthode formatant un double en String avec n décimales fixes."},
        {"term": "Promotion num", "definition": "int et double se combinent souvent en double dans les expressions."},
    ],
    explanation=(
        "dart.dev/language/built-in-types : double moyenne = 13.5; 5 / 2 vaut 2.5 (double). "
        "toInt() tronque ; round() arrondit. Attention : les comparaisons == sur double peuvent surprendre "
        "(0.1 + 0.2). Pour l'affichage examen, pct.toStringAsFixed(1) est clair. "
        "Flutter utilise double pour width, height, padding en logical pixels. "
        "Money métier : parfois int en centimes évite les erreurs flottantes."
    ),
    code=(
        "void main() {\n"
        "  double moyenne = 13.5;\n"
        "  final pourcentage = 14 / 20 * 100;\n"
        "  print('Moyenne: $moyenne');\n"
        "  print('Réussite: ${pourcentage.toStringAsFixed(1)}%');\n"
        "  print('Division 5/2 = ${5 / 2}');\n"
        "}\n"
    ),
    extra_code=(
        "void main() {\n"
        "  final largeur = 120.0;\n"
        "  final ratio = 16 / 9; // double\n"
        "  final hauteur = largeur / ratio;\n"
        "  print('Hauteur estimée: ${hauteur.toStringAsFixed(2)}');\n"
        "}\n"
    ),
    lines=[
        ("double moyenne = 13.5;", "Littéral décimal explicite."),
        ("14 / 20 * 100", "Division int → double en chaîne."),
        ("toStringAsFixed(1)", "Formatage lisible à une décimale."),
        ("5 / 2", "Résultat 2.5, pas 2."),
    ],
    errors=[
        "Comparer deux double avec == après des multiplications sans tolérance.",
        "Stocker un compteur de boucle en double sans raison.",
        "Oublier que 5 / 2 n'est pas 2 en Dart.",
        "Confondre toInt() (troncature) et round() (arrondi).",
    ],
    practices=[
        "Utilise double pour mesures physiques et ratios.",
        "Formate l'affichage utilisateur avec toStringAsFixed.",
        "Documente l'unité (px, kg, FCFA).",
        "Envisage int pour l'argent en plus petite unité.",
    ],
    question="Que renvoie l'expression 5 / 2 en Dart ?",
    source="https://dart.dev/language/built-in-types",
)

ENRICHED["bool"] = _lesson(
    intro=(
        "bool n'admet que true et false. C'est le type des conditions if, while et des propriétés "
        "comme Switch.value en Flutter. Dart refuse les truthy à la manière de C : pas de 0 ou 1 à la place de bool."
    ),
    analogy=(
        "Un interrupteur mural : seulement deux positions, allumé ou éteint — jamais « un peu allumé »."
    ),
    definition=(
        "bool : type booléen à deux valeurs littérales true et false, résultat des comparaisons et opérateurs logiques."
    ),
    definitions=[
        {"term": "Expression booléenne", "definition": "Code évalué à true ou false (score >= 10)."},
        {"term": "Littéral bool", "definition": "Mot-clé true ou false (minuscules)."},
        {"term": "Négation !", "definition": "Opérateur unaire inversant la valeur booléenne."},
    ],
    explanation=(
        "dart.dev/language/built-in-types interdit if (1). Les comparaisons produisent bool. "
        "&&, ||, ! combinent des bool avec court-circuit. "
        "Nomme les bool isAdmis, hasError pour la lisibilité. "
        "Checkbox, Switch et Visibility en Flutter consomment des bool. "
        "?? et ?. servent aux nullables mais les conditions de contrôle restent strictement bool."
    ),
    code=(
        "void main() {\n"
        "  const seuil = 10;\n"
        "  final score = 14;\n"
        "  bool admis = score >= seuil;\n"
        "  bool mention = score >= 16;\n"
        "  print('Admis: $admis, Mention: $mention');\n"
        "  print('Inverse admis: ${!admis}');\n"
        "}\n"
    ),
    extra_code=(
        "void main() {\n"
        "  final modules = <String>['M1', 'M2'];\n"
        "  final pret = modules.isNotEmpty && modules.length >= 2;\n"
        "  if (pret) {\n"
        "    print('Parcours minimal validé');\n"
        "  }\n"
        "}\n"
    ),
    lines=[
        ("bool admis = score >= seuil;", "Comparaison → bool stocké."),
        ("score >= 16", "Expression bool sans variable intermédiaire."),
        ("!admis", "Négation logique."),
        ("modules.isNotEmpty", "Getter bool sur Iterable."),
    ],
    errors=[
        "Écrire if (count) au lieu de if (count > 0).",
        "Utiliser 1 et 0 comme faux booléens.",
        "Comparer String directement sans normaliser quand la casse compte.",
        "Stocker le résultat d'une comparaison dans un int.",
    ],
    practices=[
        "Préfixes is/has/can/canShow pour les bool.",
        "Extrais les conditions complexes en variables bool nommées.",
        "Teste les deux branches true et false à l'examen.",
        "Combine comparaisons avec && et || lisiblement parenthésées.",
    ],
    question="Quelles sont les seules deux valeurs possibles d'un bool en Dart ?",
    source="https://dart.dev/language/built-in-types",
)

ENRICHED["var"] = _lesson(
    intro=(
        "Le mot-clé var demande au compilateur d'inférer le type à partir de la valeur initiale. "
        "La variable reste typée statiquement : ce n'est pas dynamic. var convient aux variables locales "
        "dont le type est évident (final titre = 'Dart' → String)."
    ),
    analogy=(
        "Tu poses un livre sur une étagère étiquetée automatiquement « roman » : "
        "tu ne peux plus y ranger un dictionnaire après coup sans erreur."
    ),
    definition=(
        "var : déclaration avec inférence de type statique au site d'initialisation ; le type est fixé ensuite."
    ),
    definitions=[
        {"term": "Inférence de type", "definition": "Déduction String, int, etc. par l'analyseur à partir du littéral ou expression."},
        {"term": "dynamic", "definition": "Type distinct désactivant les vérifications statiques — différent de var."},
        {"term": "final var", "definition": "Syntaxe invalide ; utiliser final seul avec inférence (final x = 1)."},
    ],
    explanation=(
        "dart.dev/language/variables : var name = 'Bob'; fixe name comme String. "
        "name = 1 ensuite est une erreur de compilation. "
        "Sans initialiseur, var est interdit ; utilise un type explicite ou late. "
        "Préfère type explicite pour les champs publics et API. "
        "final et const infèrent aussi sans écrire var. En examen, montre var local puis réassignation "
        "du même type."
    ),
    code=(
        "void main() {\n"
        "  var titre = 'Flutter Learning Studio';\n"
        "  var modules = 5;\n"
        "  titre = 'Révision examen';\n"
        "  modules = modules + 1;\n"
        "  print('$titre — $modules modules');\n"
        "}\n"
    ),
    extra_code=(
        "void main() {\n"
        "  var liste = <int>[1, 2, 3];\n"
        "  liste = [4, 5];\n"
        "  // liste = 'texte'; // Erreur : String n'est pas List<int>\n"
        "  print(liste);\n"
        "}\n"
    ),
    lines=[
        ("var titre = '...'", "Infère String."),
        ("var modules = 5;", "Infère int."),
        ("titre = 'Révision examen';", "Réassignation OK — même type."),
        ("<int>[1, 2, 3]", "Infère List<int> pour liste."),
    ],
    errors=[
        "Croire que var permet de changer de type (String puis int).",
        "Confondre var et dynamic (souplesse vs sécurité).",
        "Déclarer var sans initialiseur en local.",
        "Utiliser var dans les signatures de fonction (type explicite requis).",
    ],
    practices=[
        "var pour variables locales courtes et claires.",
        "Type explicite pour les membres de classe et exports.",
        "Lis les inférences proposées par l'IDE.",
        "Explique à l'oral que var n'est pas « sans type ».",
    ],
    question="Après var x = 'a';, pourquoi x = 1 provoque-t-il une erreur ?",
    source="https://dart.dev/language/variables",
)

ENRICHED["final et const"] = _lesson(
    intro=(
        "final et const empêchent la réassignation d'une variable après sa première affectation (final) "
        "ou fixent une valeur connue à la compilation (const). Ils rendent le code plus sûr et prévisible, "
        "notamment pour les constantes d'interface Flutter marquées const."
    ),
    analogy=(
        "final : sceller la boîte une fois le contenu déposé à l'ouverture du cours. "
        "const : contenu gravé dans le marbre dès la conception du programme."
    ),
    definition=(
        "final : variable assignée au plus une fois (runtime). const : valeur constante évaluable à la compilation, deeply immutable si objet."
    ),
    definitions=[
        {"term": "Compile-time constant", "definition": "Expression dont la valeur est calculée avant l'exécution (const)."},
        {"term": "Runtime constant", "definition": "Valeur fixée à l'exécution mais non réassignable (final)."},
        {"term": "const constructor", "definition": "Constructeur Flutter/Dart produisant des instances immuables const."},
    ],
    explanation=(
        "final heure = DateTime.now(); est valide. const maintenant = DateTime.now(); est interdit car now() n'est pas compile-time. "
        "const list = [1, 2]; rend la référence et le contenu figés pour cette constante. "
        "final list = [1, 2]; permet list.add(3) si la variable n'est pas réassignée mais le contenu de la liste reste mutable. "
        "Préfère final par défaut pour les locales ; const pour vraies constantes (padding, durées fixes). "
        "En Flutter, const Widget réduit les rebuilds inutiles."
    ),
    code=(
        "void main() {\n"
        "  final dateExamen = '14 déc. 2026';\n"
        "  const objectifScore = 10;\n"
        "  final scores = <int>[12, 14];\n"
        "  scores.add(16);\n"
        "  print('$dateExamen — seuil $objectifScore — $scores');\n"
        "}\n"
    ),
    extra_code=(
        "class Config {\n"
        "  static const maxAttempts = 3;\n"
        "  static final label = 'Session ${DateTime.now().year}';\n"
        "}\n\n"
        "void main() {\n"
        "  print(Config.maxAttempts);\n"
        "  print(Config.label);\n"
        "}\n"
    ),
    lines=[
        ("final dateExamen = ...", "Assignation unique à l'exécution."),
        ("const objectifScore = 10;", "Constante de compilation."),
        ("scores.add(16);", "Liste final mais mutable en contenu."),
        ("static const maxAttempts", "Constante de classe compile-time."),
    ],
    errors=[
        "Écrire const x = DateTime.now();",
        "Réassigner une variable final après initialisation.",
        "Confondre final (référence) et immuabilité profonde de la collection.",
        "Oublier const sur les widgets statiques en Flutter (perte d'optimisation).",
    ],
    practices=[
        "Utilise final par défaut pour les variables locales.",
        "const pour littéraux et configurations fixes.",
        "Documente pourquoi une valeur doit être compile-time.",
        "Distingue-oralement final vs const à l'examen.",
    ],
    question="Pourquoi const DateTime.now() est-il invalide ?",
    source="https://dart.dev/language/variables",
)

ENRICHED["Interpolation de chaînes"] = _lesson(
    intro=(
        "L'interpolation permet d'incorporer des valeurs ou des expressions dans une String sans concaténation "
        "lourde. La syntaxe $nom pour une variable simple et ${expression} pour un calcul ou un appel de méthode "
        "est idiomatique en Dart et très visible dans les Text Flutter."
    ),
    analogy=(
        "Comme un formulaire à trous : « Bonjour _____ , tu as _____ points » où chaque trou est rempli "
        "automatiquement par le programme."
    ),
    definition=(
        "Interpolation de chaînes : insertion d'une valeur dans un littéral String via $identifiant ou ${expression}."
    ),
    definitions=[
        {"term": "Concaténation", "definition": "Jonction de String avec + ; souvent moins lisible que l'interpolation."},
        {"term": "toString()", "definition": "Méthode appelée implicitement pour convertir un objet en texte dans ${}."},
        {"term": "Littéral multiligne", "definition": "String avec triple quotes '''...''' pour plusieurs lignes."},
    ],
    explanation=(
        "dart.dev/language/built-in-types : '$name' insère la variable. '${3 + 4}' évalue l'expression. "
        "Pour accéder à une propriété : '${user.name}'. Évite 'Total: ' + total.toString() + ' FCFA'. "
        "Les échappements : utiliser \\' dans une chaîne simple quotes. "
        "En Flutter : Text('Score: $score'). L'interpolation fonctionne avec les types qui ont toString utile. "
        "Attention : ${obj} sur un objet complexe peut afficher Instance of 'Classe' si toString n'est pas redéfini."
    ),
    code=(
        "void main() {\n"
        "  final nom = 'Fatou';\n"
        "  final score = 14;\n"
        "  final message = 'Bravo $nom, score ${score + 1} après bonus.';\n"
        "  print(message);\n"
        "}\n"
    ),
    extra_code=(
        "void main() {\n"
        "  const devise = 'FCFA';\n"
        "  final prix = 1500;\n"
        "  print('''\n"
        "Reçu\n"
        "Montant: $prix $devise\n"
        "''');\n"
        "}\n"
    ),
    lines=[
        ("'Bravo $nom'", "Interpolation simple d'une variable."),
        ("'${score + 1}'", "Interpolation d'une expression numérique."),
        ("''' ... '''", "String multiligne avec interpolations possibles."),
    ],
    errors=[
        "Écrire $score + 1 sans accolades (ne calcule pas comme attendu).",
        "Oublier les quotes autour de la String entière.",
        "Concaténer abusivement avec + et toString().",
        "Interpolator un nullable sans gérer null (affichage « null »).",
    ],
    practices=[
        "Utilise ${} dès qu'il y a un opérateur ou un appel.",
        "Garde les phrases lisibles en français pour l'examen.",
        "Préfère l'interpolation dans les messages utilisateur Flutter.",
        "Teste l'affichage avec valeurs limites (0, chaîne vide).",
    ],
    question="Quand faut-il écrire ${} au lieu de $ seul ?",
    source="https://dart.dev/language/built-in-types",
)

ENRICHED["Conversion de types"] = _lesson(
    intro=(
        "La conversion (cast ou parsing) transforme une valeur d'un type vers un autre. "
        "Dart distingue la conversion explicite (int.parse, toDouble) du cast avec as en contexte orienté objet. "
        "Les entrées utilisateur arrivent souvent en String : la conversion est indispensable avant les calculs."
    ),
    analogy=(
        "Changer des euros en francs CFA : il faut un taux (méthode) ; sinon la banque refuse la transaction "
        "(FormatException)."
    ),
    definition=(
        "Conversion de type : transformation syntaxiquement explicite entre types compatibles "
        "(parse, toString, toInt, as, num parsing)."
    ),
    definitions=[
        {"term": "int.parse", "definition": "Convertit une String en int ; lève FormatException si invalide."},
        {"term": "int.tryParse", "definition": "Comme parse mais renvoie null en cas d'échec."},
        {"term": "toStringAsFixed", "definition": "Méthode double pour formater un nombre décimal en String."},
    ],
    explanation=(
        "int.parse('42') → 42. double.parse('3.14'). '14'.toString() pour l'inverse. "
        "(42).toDouble() pour int → double. Le cast as String s'utilise sur des références dynamiques ou Object. "
        "Évite les casts aveugles : vérifie avec is avant as pour limiter les exceptions. "
        "Pour l'examen, montre parse + gestion d'erreur avec try/catch ou tryParse. "
        "En Flutter, TextEditingController.text est String : parse avant addition."
    ),
    code=(
        "void main() {\n"
        "  final saisie = '14';\n"
        "  final note = int.parse(saisie);\n"
        "  final doublee = note.toDouble();\n"
        "  print('Entier $note, décimal $doublee, texte ${note.toString()}');\n"
        "}\n"
    ),
    extra_code=(
        "void main() {\n"
        "  final maybe = int.tryParse('abc');\n"
        "  if (maybe == null) {\n"
        "    print('Saisie invalide pour un entier');\n"
        "  } else {\n"
        "    print('Valeur $maybe');\n"
        "  }\n"
        "}\n"
    ),
    lines=[
        ("int.parse(saisie)", "Parsing strict — exception si échec."),
        ("note.toDouble()", "Conversion int vers double."),
        ("int.tryParse('abc')", "Retourne null sans exception."),
    ],
    errors=[
        "Appeler int.parse sur une chaîne non numérique sans try/catch.",
        "Confondre cast as et parsing.",
        "Oublier que / entre int retourne num/double selon contexte.",
        "Utiliser == entre double sans tolérance pour les comparaisons métier.",
    ],
    practices=[
        "Préfère tryParse pour les données utilisateur.",
        "Valide la saisie avant calcul et affichage.",
        "Documente le format attendu (entier vs décimal).",
        "Formate l'affichage des double avec toStringAsFixed si besoin.",
    ],
    question="Que renvoie int.tryParse('12abc') ?",
    source="https://dart.dev/language/built-in-types",
)

ENRICHED["Opérateurs arithmétiques"] = _lesson(
    intro=(
        "Les opérateurs arithmétiques +, -, *, /, ~/ et % manipulent les types num (int et double). "
        "Connaître la différence entre division / (résultat pouvant être double) et ~/ (quotient entier) "
        "est un classique d'examen. Le modulo % donne le reste d'une division entière."
    ),
    analogy=(
        "Partager 17 bonbons entre 5 enfants : / donne une part décimale théorique, ~/ donne 3 bonbons chacun, "
        "% indique qu'il en reste 2."
    ),
    definition=(
        "Opérateurs arithmétiques binaires sur num : addition, soustraction, multiplication, division, division entière, modulo."
    ),
    definitions=[
        {"term": "Division /", "definition": "Si les opérandes sont int, le résultat peut être num (souvent double si non entier)."},
        {"term": "Division ~/", "definition": "Quotient entier tronqué vers zéro."},
        {"term": "Modulo %", "definition": "Reste de la division euclidienne sur entiers."},
    ],
    explanation=(
        "dart.dev/language/operators documente la précédence et les types résultants. "
        "5 + 2 → 7 ; 5 / 2 → 2.5 ; 5 ~/ 2 → 2 ; 5 % 2 → 1. "
        "L'opérateur unaire - inverse le signe. ++i et i++ existent sur les variables modifiables. "
        "Attention à la division par zéro qui lève une exception. "
        "Pour des pourcentages : (score / max * 100) en double ou convertir explicitement."
    ),
    code=(
        "void main() {\n"
        "  print(17 / 5);\n"
        "  print(17 ~/ 5);\n"
        "  print(17 % 5);\n"
        "  print(2 + 3 * 4);\n"
        "}\n"
    ),
    extra_code=(
        "void main() {\n"
        "  final points = 14;\n"
        "  final max = 20;\n"
        "  final pct = points / max * 100;\n"
        "  print('Réussite : ${pct.toStringAsFixed(1)} %');\n"
        "}\n"
    ),
    lines=[
        ("17 / 5", "Division → 3.4 (double)."),
        ("17 ~/ 5", "Quotient entier → 3."),
        ("17 % 5", "Reste → 2."),
        ("2 + 3 * 4", "Priorité * avant + → 14."),
    ],
    errors=[
        "Attendre un int avec / quand le résultat n'est pas entier.",
        "Confondre ~/ et %.",
        "Oublier les parenthèses dans des formules mixtes.",
        "Diviser par zéro.",
    ],
    practices=[
        "Utilise ~/ pour indices et pagination.",
        "Utilise % pour alternance pair/impair ou cycles.",
        "Parenthèse les expressions longues.",
        "Teste les cas limites (0, négatifs) avant l'examen.",
    ],
    question="Quelle est la valeur de 7 ~/ 2 et de 7 % 2 en Dart ?",
    source="https://dart.dev/language/operators",
)

ENRICHED["Opérateurs de comparaison"] = _lesson(
    intro=(
        "Les opérateurs ==, !=, <, >, <=, >= comparent deux valeurs et produisent toujours un bool. "
        "Ils alimentent les branches if, les boucles while et les validations de données. "
        "Ne pas confondre = (affectation) et == (égalité) est une compétence de base testée à chaque examen."
    ),
    analogy=(
        "Comparer la taille de deux élèves : le résultat n'est pas un nombre à stocker dans une note, "
        "mais une réponse oui/non « le premier est-il plus grand ? »."
    ),
    definition=(
        "Opérateurs relationnels : expressions dont le type de résultat est bool."
    ),
    definitions=[
        {"term": "==", "definition": "Égalité de valeur selon les règles du type (pas l'identité mémoire pour les objets)."},
        {"term": "!=", "definition": "Négation de l'égalité."},
        {"term": "Identical", "definition": "Fonction testant si deux références pointent vers le même objet."},
    ],
    explanation=(
        "dart.dev/language/operators : les comparaisons exigent des types compatibles ou des promotions num. "
        "3 == 3.0 peut être vrai via num. Comparer des String est sensible à la casse par défaut. "
        "Les objets personnalisés peuvent override == et hashCode. "
        "Pour trier des listes, compareTo sur String retourne int négatif/zéro/positif. "
        "En conditions composées, les comparaisons sont évaluées avant && et || (précédence)."
    ),
    code=(
        "void main() {\n"
        "  final score = 14;\n"
        "  print(score >= 10);\n"
        "  print(score == 14);\n"
        "  print('dart' == 'Dart');\n"
        "  print(3 == 3.0);\n"
        "}\n"
    ),
    extra_code=(
        "void main() {\n"
        "  final a = 'b';\n"
        "  final b = 'b';\n"
        "  print('Valeurs égales: ${a == b}, identiques: ${identical(a, b)}');\n"
        "}\n"
    ),
    lines=[
        ("score >= 10", "true si admis avec seuil 10."),
        ("score == 14", "Égalité stricte de valeur."),
        ("'dart' == 'Dart'", "false — casse différente."),
    ],
    errors=[
        "Écrire if (x = 5) au lieu de if (x == 5).",
        "Comparer double avec == sans marge pour calculs flottants.",
        "Supposer que == teste l'identité mémoire pour toutes les classes.",
        "Comparer des types incompatibles sans conversion explicite.",
    ],
    practices=[
        "Nomme les bool résultants (isAdmis, isValid).",
        "Utilise compareTo ou toLowerCase pour String insensibles à la casse.",
        "Teste les bornes (=10) dans les seuils d'examen.",
        "Lis la condition à voix haute avant de coder.",
    ],
    question="Que renvoie l'expression 10 >= 10 ?",
    source="https://dart.dev/language/operators",
)

ENRICHED["Opérateurs logiques"] = _lesson(
    intro=(
        "&& (ET), || (OU) et ! (NON) combinent des expressions booléennes. Dart évalue en court-circuit : "
        "si le premier opérande de && est false, le second n'est pas évalué. "
        "Ces opérateurs structurent les règles métier complexes (âge ET consentement, admin OU modérateur)."
    ),
    analogy=(
        "Accès à la salle d'examen : avoir sa convocation ET sa carte d'identité. "
        "Une seule condition manquante suffit à refuser l'entrée (&&)."
    ),
    definition=(
        "Opérateurs logiques booléens : conjunction (&&), disjunction (||), negation (!)."
    ),
    definitions=[
        {"term": "Court-circuit", "definition": "Arrêt de l'évaluation dès que le résultat est déterminé."},
        {"term": "Expression booléenne", "definition": "Expression de type bool utilisable dans if et while."},
        {"term": "Priorité", "definition": "! avant && avant || ; utiliser des parenthèses si doute."},
    ],
    explanation=(
        "true && false → false. true || false → true. !true → false. "
        "Dart n'autorise pas if (1) : la condition doit être bool. "
        "Combine comparaisons : age >= 18 && hasTicket. "
        "Évite les conditions imbriquées illisibles : extrais en variables bool nommées. "
        "?? (null-coalescing) n'est pas logique mais complète souvent les vérifs de null avec &&."
    ),
    code=(
        "void main() {\n"
        "  final age = 20;\n"
        "  final inscrit = true;\n"
        "  final peutPasser = age >= 18 && inscrit;\n"
        "  final admin = false;\n"
        "  final mod = true;\n"
        "  print(peutPasser);\n"
        "  print(admin || mod);\n"
        "  print(!peutPasser);\n"
        "}\n"
    ),
    extra_code=(
        "void main() {\n"
        "  String? pseudo;\n"
        "  final affiche = (pseudo != null && pseudo.isNotEmpty);\n"
        "  print('Profil valide: $affiche');\n"
        "  pseudo = 'awa';\n"
        "  print(pseudo != null && pseudo.length > 2);\n"
        "}\n"
    ),
    lines=[
        ("age >= 18 && inscrit", "Les deux doivent être vrais."),
        ("admin || mod", "Vrai si au moins l'un est vrai."),
        ("!peutPasser", "Inverse le booléen."),
    ],
    errors=[
        "Utiliser & ou | bit à bit au lieu de && et || sur des bool.",
        "Oublier des parenthèses dans des combinaisons longues.",
        "Évaluer une propriété sur null sans ?. avant &&.",
        "Inverser || et && dans les règles de permission.",
    ],
    practices=[
        "Extrais les sous-conditions en variables nommées.",
        "Parenthèse les mélanges && et ||.",
        "Utilise ?. pour chaîner des accès nullable.",
        "Table de vérité sur papier pour 2–3 variables.",
    ],
    question="Que vaut false || (true && false) ?",
    source="https://dart.dev/language/operators",
)

# ─── Module 3 : Conditions et structures de contrôle ───────────────────────

ENRICHED["if, else, else if, switch"] = _lesson(
    intro=(
        "Les structures de branchement dirigent le flux d'exécution selon des conditions booléennes ou "
        "la valeur d'une expression. if / else if / else couvrent les choix exclusifs ; switch sélectionne "
        "parmi des cas souvent discrèts. Ces outils modélisent les décisions de ton application (admis/ajourné, menu, mode)."
    ),
    analogy=(
        "Un carrefour avec panneaux : si tu viens du nord et que le feu est vert, tu tournes à droite ; "
        "sinon tu continues ; switch, c'est un distributeur avec un bouton par boisson."
    ),
    definition=(
        "Branchement conditionnel : exécution sélective de blocs via if (bool), chaîne else if, else par défaut, "
        "ou switch sur une valeur avec cases et default."
    ),
    definitions=[
        {"term": "if", "definition": "Exécute un bloc si la condition est true."},
        {"term": "else if", "definition": "Teste une nouvelle condition si les précédentes sont false."},
        {"term": "switch", "definition": "Multi-branches sur une expression ; chaque case marque un chemin (fall-through géré en Dart 3)."},
    ],
    explanation=(
        "dart.dev/language/branches documente la syntaxe et les patterns modernes. "
        "if (note >= 10) { ... } else if (note >= 8) { ... } else { ... }. "
        "Exactement une branche else if / else s'exécute dans une chaîne. "
        "switch (jour) { case 'lun': ... break ou syntaxe Dart 3 sans break explicite selon forme. "
        "Pour l'examen niveau débutant, maîtrise switch classique avec case et default. "
        "Chaque bloc est délimité par des accolades ; évite le « dangling else » avec des accolades systématiques."
    ),
    code=(
        "void main() {\n"
        "  final note = 14;\n"
        "  if (note >= 16) {\n"
        "    print('Très bien');\n"
        "  } else if (note >= 10) {\n"
        "    print('Admis');\n"
        "  } else {\n"
        "    print('À retravailler');\n"
        "  }\n\n"
        "  const niveau = 'B';\n"
        "  switch (niveau) {\n"
        "    case 'A':\n"
        "      print('Excellent');\n"
        "    case 'B':\n"
        "      print('Bien');\n"
        "    default:\n"
        "      print('Autre');\n"
        "  }\n"
        "}\n"
    ),
    extra_code=(
        "void main() {\n"
        "  final temp = 32;\n"
        "  final label = switch (temp) {\n"
        "    < 20 => 'Froid',\n"
        "    < 30 => 'Doux',\n"
        "    _ => 'Chaud',\n"
        "  };\n"
        "  print(label);\n"
        "}\n"
    ),
    lines=[
        ("if (note >= 16)", "Condition booléenne entre parenthèses."),
        ("else if (note >= 10)", "Alternative testée seulement si le if initial est false."),
        ("switch (niveau)", "Sélection selon la valeur de niveau."),
        ("default:", "Cas de repli si aucun case ne correspond."),
    ],
    errors=[
        "Mettre une affectation = dans la condition au lieu de ==.",
        "Oublier les accolades sur des blocs multi-lignes.",
        "Ordre incorrect des else if (condition générale avant la spécifique).",
        "Switch sans default quand des valeurs imprévues sont possibles.",
    ],
    practices=[
        "Teste les valeurs frontière (10, 16) pour les seuils.",
        "Préfère switch pour plusieurs constantes du même type.",
        "Garde les blocs courts ; extrais en fonctions si besoin.",
        "Utilise des bool nommés pour alléger les conditions complexes.",
    ],
    question="Dans une chaîne if / else if / else, combien de blocs s'exécutent au maximum ?",
    source="https://dart.dev/language/branches",
)

ENRICHED["if"] = _lesson(
    intro=(
        "L'instruction if exécute un bloc uniquement lorsque sa condition booléenne est true. "
        "C'est la structure de décision la plus simple : sans if, un programme enchaînerait toujours "
        "les mêmes lignes. Toute entrée utilisateur ou score d'examen déclenche des if en Dart et Flutter."
    ),
    analogy=(
        "À un passage piéton : si le feu est vert pour les piétons, tu traverses ; "
        "sinon tu restes sur le trottoir — la décision dépend d'une condition binaire."
    ),
    definition=(
        "if (condition) { bloc } : condition de type bool ; le bloc s'exécute zero ou une fois si true."
    ),
    definitions=[
        {"term": "Condition", "definition": "Expression bool entre parenthèses après if."},
        {"term": "Bloc", "definition": "Ensemble d'instructions entre { } associé au if."},
        {"term": "Branche", "definition": "Chemin d'exécution pris selon la vérité de la condition."},
    ],
    explanation=(
        "dart.dev/language/branches : if (score >= 10) { print('Admis'); }. "
        "Sans else, un if false ne fait rien. Les accolades sont obligatoires pour les blocs multi-lignes ; "
        "une seule instruction peut suivre sans accolades (style déconseillé en examen). "
        "La condition ne doit jamais utiliser = pour comparer. "
        "Combine des comparaisons et && pour des règles métier (âge >= 18 && inscrit)."
    ),
    code=(
        "void main() {\n"
        "  final note = 14;\n"
        "  if (note >= 10) {\n"
        "    print('Félicitations, tu es admis.');\n"
        "  }\n"
        "  print('Fin du programme');\n"
        "}\n"
    ),
    extra_code=(
        "void main() {\n"
        "  final pseudonyme = 'awa';\n"
        "  if (pseudonyme.length >= 3 && pseudonyme.isNotEmpty) {\n"
        "    print('Pseudo valide pour l\\'inscription');\n"
        "  }\n"
        "}\n"
    ),
    lines=[
        ("if (note >= 10)", "Condition bool — comparaison."),
        ("{ print(...); }", "Corps exécuté seulement si true."),
        ("print('Fin du programme');", "Toujours exécuté après le if."),
        ("&& pseudonyme.isNotEmpty", "ET logique dans la condition."),
    ],
    errors=[
        "Écrire if (note = 10) — affectation au lieu de ==.",
        "Mettre un int dans la condition (interdit en null-safe Dart).",
        "Oublier les accolades et ajouter une ligne qui ne dépend pas du if.",
        "Inverser la logique (>= au lieu de <) sans retester.",
    ],
    practices=[
        "Teste avec une valeur qui rend le if true et une false.",
        "Utilise des bool nommés pour alléger les conditions longues.",
        "Accolades systématiques pour les blocs en examen.",
        "Relis la condition à voix haute avant de coder.",
    ],
    question="Que se passe-t-il si la condition d'un if est false et qu'il n'y a pas de else ?",
    source="https://dart.dev/language/branches",
)

ENRICHED["else"] = _lesson(
    intro=(
        "else fournit le chemin alternatif quand le if associé est false. "
        "Exactement une des deux branches (if ou else) s'exécute — jamais les deux. "
        "C'est le mécanisme standard pour modéliser un choix binaire (admis / ajourné, connecté / invité)."
    ),
    analogy=(
        "Si tu as réussi l'examen, tu passes au module suivant ; sinon tu repasses la session — "
        "deux issues, une seule réelle pour chaque étudiant."
    ),
    definition=(
        "else { bloc } : exécuté uniquement lorsque la condition du if précédent est false."
    ),
    definitions=[
        {"term": "if-else", "definition": "Paire complémentaire couvrant true et false."},
        {"term": "Exclusivité", "definition": "Un seul des deux blocs s'exécute par évaluation."},
        {"term": "Bloc else", "definition": "Instructions entre accolades après le mot-clé else."},
    ],
    explanation=(
        "dart.dev/language/branches montre if (score >= 10) { ... } else { ... }. "
        "else ne peut suivre que un if (éventuellement else if). "
        "else seul sans if est une erreur de syntaxe. "
        "Pour Flutter, if/else choisit souvent quel widget afficher (dans une collection avec spread). "
        "Évite les else vides ; reformule la condition si une branche est inutile."
    ),
    code=(
        "void main() {\n"
        "  final score = 8;\n"
        "  if (score >= 10) {\n"
        "    print('Admis');\n"
        "  } else {\n"
        "    print('À retravailler — score: $score');\n"
        "  }\n"
        "}\n"
    ),
    extra_code=(
        "void main() {\n"
        "  final estConnecte = false;\n"
        "  final message = estConnecte ? 'Bienvenue' : 'Connecte-toi';\n"
        "  // if/else équivalent au ternaire ci-dessus pour l'affichage\n"
        "  if (estConnecte) {\n"
        "    print('Bienvenue');\n"
        "  } else {\n"
        "    print(message);\n"
        "  }\n"
        "}\n"
    ),
    lines=[
        ("if (score >= 10)", "Test du seuil d'admission."),
        ("else {", "Branche quand la condition est false."),
        ("print('À retravailler')", "Action alternative garantie si score < 10."),
    ],
    errors=[
        "Ajouter else sans bloc if correspondant.",
        "Dupliquer la logique dans if et else au lieu de factoriser.",
        "Mettre du code entre if et else (syntaxe invalide).",
        "Croire que else s'exécute toujours (seulement si if false).",
    ],
    practices=[
        "Couvre toujours les deux cas dans tes tests mentaux.",
        "Teste la valeur limite (= 10) sur les seuils.",
        "Garde les blocs if/else symétriques en longueur quand possible.",
        "Préfère early return dans les fonctions pour réduire les else imbriqués.",
    ],
    question="Si le if est true, le bloc else s'exécute-t-il ?",
    source="https://dart.dev/language/branches",
)

ENRICHED["else if"] = _lesson(
    intro=(
        "else if enchaîne des tests supplémentaires après un if initial false. "
        "Dès qu'une condition else if est true, son bloc s'exécute et le reste de la chaîne est ignoré. "
        "Idéal pour les tranches (notes A/B/C) ou plusieurs seuils ordonnés."
    ),
    analogy=(
        "Plusieurs panneaux à la suite : « si > 16 mention », sinon « si >= 10 admis », sinon « à revoir » — "
        "on s'arrête au premier panneau qui correspond."
    ),
    definition=(
        "else if (condition) { bloc } : testé séquentiellement après un if ou un autre else if false."
    ),
    definitions=[
        {"term": "Chaîne conditionnelle", "definition": "if / else if / ... / else optionnel."},
        {"term": "Évaluation séquentielle", "definition": "Les tests s'arrêtent au premier true."},
        {"term": "Mutual exclusion", "definition": "Au plus un bloc de la chaîne s'exécute."},
    ],
    explanation=(
        "dart.dev/language/branches : ordre du plus restrictif au plus général évite les pièges. "
        "Exemple température : if (t < 0) ... else if (t < 20) ... else .... "
        "Un else final attrape les cas restants. "
        "Ne pas confondre avec plusieurs if indépendants qui pourraient tous s'exécuter. "
        "En examen, trace un tableau de valeurs test et le bloc atteint pour chacune."
    ),
    code=(
        "void main() {\n"
        "  final note = 12;\n"
        "  if (note >= 16) {\n"
        "    print('Mention bien');\n"
        "  } else if (note >= 14) {\n"
        "    print('Bien');\n"
        "  } else if (note >= 10) {\n"
        "    print('Admis');\n"
        "  } else {\n"
        "    print('Non admis');\n"
        "  }\n"
        "}\n"
    ),
    extra_code=(
        "void main() {\n"
        "  final temp = 32;\n"
        "  if (temp < 20) {\n"
        "    print('Froid');\n"
        "  } else if (temp < 30) {\n"
        "    print('Doux');\n"
        "  } else {\n"
        "    print('Chaud');\n"
        "  }\n"
        "}\n"
    ),
    lines=[
        ("else if (note >= 14)", "Deuxième test si le premier if false."),
        ("else if (note >= 10)", "Troisième palier — ordre important."),
        ("else { print('Non admis'); }", "Filet pour toutes les autres valeurs."),
    ],
    errors=[
        "Mettre note >= 10 avant note >= 16 (condition large qui masque la spécifique).",
        "Oublier le else final pour les cas imprévus.",
        "Enchaîner des if séparés en croyant avoir une chaîne exclusive.",
        "Conditions qui se chevauchent sans intention claire.",
    ],
    practices=[
        "Ordonne les seuils du plus exigeant au plus permissif.",
        "Ajoute un else ou un dernier else if fourre-tout documenté.",
        "Trace 3 valeurs tests sur papier avant l'examen oral.",
        "Extrait les seuils en constantes nommées (seuilAdmis).",
    ],
    question="Pourquoi placer else if (note >= 10) avant else if (note >= 16) est-il une erreur ?",
    source="https://dart.dev/language/branches",
)

ENRICHED["switch"] = _lesson(
    intro=(
        "switch sélectionne un bloc selon la valeur d'une expression (souvent int, String, enum). "
        "Chaque case correspond à une valeur constante ; default gère le reste. "
        "Dart 3 enrichit switch avec patterns ; pour l'examen débutant, maîtrise la forme classique."
    ),
    analogy=(
        "Un distributeur de boissons : appuyer sur A, B ou C déclenche un circuit différent — "
        "pas de mélange, une touche active à la fois."
    ),
    definition=(
        "switch (expression) { case valeur: instructions; default: ... } — sélection multi-valeurs."
    ),
    definitions=[
        {"term": "case", "definition": "Étiquette de valeur constante comparée à l'expression du switch."},
        {"term": "default", "definition": "Branche exécutée si aucun case ne correspond."},
        {"term": "Expression de sélection", "definition": "Valeur évaluée une fois puis comparée aux cases."},
    ],
    explanation=(
        "dart.dev/language/branches documente switch sur String, int et types énumérés. "
        "En Dart 3, les cases d'un même switch peuvent continuer sans break explicite selon la forme ; "
        "vérifie la version cours pour l'examen. "
        "Préfère switch quand tu compares une variable à plusieurs constantes disjointes. "
        "Pour des intervalles numériques, else if reste plus lisible. "
        "Switch expression (Dart 3) : final label = switch (x) { 1 => 'un', _ => 'autre' };"
    ),
    code=(
        "void main() {\n"
        "  const module = 'M3';\n"
        "  switch (module) {\n"
        "    case 'M1':\n"
        "      print('Introduction');\n"
        "    case 'M2':\n"
        "      print('Variables');\n"
        "    case 'M3':\n"
        "      print('Conditions et boucles');\n"
        "    default:\n"
        "      print('Autre module');\n"
        "  }\n"
        "}\n"
    ),
    extra_code=(
        "enum Statut { enCours, valide, rejete }\n\n"
        "void main() {\n"
        "  const s = Statut.valide;\n"
        "  switch (s) {\n"
        "    case Statut.enCours:\n"
        "      print('Continuer');\n"
        "    case Statut.valide:\n"
        "      print('OK');\n"
        "    case Statut.rejete:\n"
        "      print('Corriger');\n"
        "  }\n"
        "}\n"
    ),
    lines=[
        ("switch (module)", "Expression scrutée (ici String const)."),
        ("case 'M3':", "Correspondance littérale."),
        ("default:", "Repli si aucune valeur connue."),
        ("enum Statut", "Switch fréquent sur énumérations."),
    ],
    errors=[
        "Oublier default quand des valeurs imprévues arrivent (API, saisie).",
        "Dupliquer deux case identiques (erreur d'analyse).",
        "Utiliser switch pour des plages continues sans patterns adaptés.",
        "Comparer des String sans tenir compte de la casse métier.",
    ],
    practices=[
        "Liste les valeurs possibles avant d'écrire les cases.",
        "default avec message ou log pour les cas inattendus.",
        "Préfère enum + switch pour les états finis en Flutter.",
        "Consulte dart.dev pour la sémantique break en Dart 3.",
    ],
    question="Quand préférer switch à une série de if comparant la même variable ?",
    source="https://dart.dev/language/branches",
)

ENRICHED["Opérateur ternaire"] = _lesson(
    intro=(
        "L'opérateur conditionnel condition ? exprSiVrai : exprSiFaux est une expression, pas une instruction : "
        "il produit une valeur utilisable dans une affectation ou un argument. "
        "Tu le retrouveras dans les widgets Flutter pour choisir un texte ou une couleur selon l'état."
    ),
    analogy=(
        "Une question courte intégrée dans une phrase : « Tu es admis ? Oui alors félicitations, sinon courage. » "
        "La réponse complète forme une seule valeur texte."
    ),
    definition=(
        "Opérateur ternaire : expression bool ? expression1 : expression2 ; types des deux branches doivent être compatibles."
    ),
    definitions=[
        {"term": "Expression", "definition": "Construction qui produit une valeur (contrairement à une instruction)."},
        {"term": "Instruction", "definition": "Effet sans valeur utile (ex. if avec blocs void)."},
        {"term": "Cascade ternaire", "definition": "Imbrication a ? b : c ? d : e — à éviter si illisible."},
    ],
    explanation=(
        "dart.dev/language/operators : final statut = score >= 10 ? 'OK' : 'KO'; "
        "Les deux branches doivent retourner un type assignable (souvent le même). "
        "Utile dans Text(isError ? 'Erreur' : 'OK') en Flutter. "
        "Pour la logique lourde, préfère if/else sur plusieurs lignes. "
        "Le ternaire s'évalue entièrement pour la branche choisie uniquement (pas les deux). "
        "Attention à la précédence : parenthèse si mélangé avec + ou ??."
    ),
    code=(
        "void main() {\n"
        "  final score = 9;\n"
        "  final message = score >= 10 ? 'Admis' : 'Session de rattrapage';\n"
        "  final bonus = score >= 10 ? 2 : 0;\n"
        "  print('$message (bonus $bonus)');\n"
        "}\n"
    ),
    extra_code=(
        "String label(bool actif) => actif ? 'En ligne' : 'Hors ligne';\n\n"
        "void main() {\n"
        "  print(label(true));\n"
        "  print(label(false));\n"
        "}\n"
    ),
    lines=[
        ("score >= 10 ? 'Admis' : '...'", "Choisit une String selon le bool."),
        ("final bonus = ... ? 2 : 0;", "Branches int compatibles."),
        ("label(bool actif) => ...", "Fonction fléchée retournant un ternaire."),
    ],
    errors=[
        "Utiliser des statements (if { }) à la place des expressions dans le ternaire.",
        "Branches de types incompatibles sans promotion commune.",
        "Imbriquer trop de ternaires (illisible à l'examen).",
        "Oublier les deux points : entre les branches.",
    ],
    practices=[
        "Réserve le ternaire aux choix simples deux valeurs.",
        "Extrais en variable bool avant le ternaire si la condition est longue.",
        "Aligne les types des deux branches explicitement.",
        "Préfère if/else pour plus de deux issues métier.",
    ],
    question="Le ternaire est-il une expression ou une instruction ? Justifie.",
    source="https://dart.dev/language/operators",
)

ENRICHED["Boucle for, Boucle while, Boucle do while"] = _lesson(
    intro=(
        "Les boucles répètent un bloc d'instructions. for contrôle initialisation, condition et mise à jour ; "
        "for-in parcourt les éléments d'un Iterable. while teste la condition avant chaque tour ; "
        "do-while exécute au moins une fois puis teste. Ensemble, elles couvrent comptage, parcours et attente."
    ),
    analogy=(
        "for : « Fais 10 pompes » avec compteur affiché. while : « Continue tant que la musique joue. » "
        "do-while : « Goûte la soupe au moins une fois, puis décide si tu en reprends. »"
    ),
    definition=(
        "Structures itératives : for (init; condition; update), for (var e in iterable), while (condition), do { } while (condition)."
    ),
    definitions=[
        {"term": "Itération", "definition": "Une exécution complète du corps de la boucle."},
        {"term": "Boucle infinie", "definition": "Condition toujours vraie sans progression — à éviter."},
        {"term": "for-in", "definition": "Parcours séquentiel des éléments d'une collection Iterable."},
    ],
    explanation=(
        "dart.dev/language/loops : for (var i = 0; i < 5; i++) print(i); affiche 0..4. "
        "for (final mot in mots) traite chaque élément sans index. "
        "while (attempts < 3) convient quand le nombre de tours est inconnu à l'avance. "
        "do { ... } while (cond); n'oublie pas le point-virgule final. "
        "En examen, calcule le nombre d'itérations sur papier avant de répondre. "
        "Flutter utilise des boucles pour construire des listes de widgets (List.generate)."
    ),
    code=(
        "void main() {\n"
        "  for (var i = 1; i <= 3; i++) {\n"
        "    print('Tour for $i');\n"
        "  }\n\n"
        "  final modules = ['M1', 'M2', 'M3'];\n"
        "  for (final m in modules) {\n"
        "    print('Module $m');\n"
        "  }\n\n"
        "  var j = 0;\n"
        "  while (j < 2) {\n"
        "    print('while $j');\n"
        "    j++;\n"
        "  }\n\n"
        "  var k = 0;\n"
        "  do {\n"
        "    print('do-while $k');\n"
        "    k++;\n"
        "  } while (k < 2);\n"
        "}\n"
    ),
    extra_code=(
        "void main() {\n"
        "  final notes = [12, 8, 15];\n"
        "  var somme = 0;\n"
        "  for (final n in notes) {\n"
        "    somme += n;\n"
        "  }\n"
        "  print('Moyenne ${somme / notes.length}');\n"
        "}\n"
    ),
    lines=[
        ("for (var i = 1; i <= 3; i++)", "Boucle comptée classique."),
        ("for (final m in modules)", "for-in sans index."),
        ("while (j < 2)", "Peut ne jamais entrer si condition fausse initialement."),
        ("} while (k < 2);", "do-while : test après le corps."),
    ],
    errors=[
        "Oublier d'incrémenter la variable dans while (boucle infinie).",
        "Confondre < et <= dans le nombre de tours.",
        "Oublier le ; après while dans do-while.",
        "Modifier une collection pendant un for-in sans précaution.",
    ],
    practices=[
        "Préfère for-in pour parcourir des listes simples.",
        "Utilise for classique quand tu as besoin de l'index.",
        "Vérifie la condition initiale pour while vs do-while.",
        "Nomme les variables de compteur de façon explicite (index, attempt).",
    ],
    question="Combien de fois s'exécute le corps d'un do-while si la condition est false dès le premier test après le corps ?",
    source="https://dart.dev/language/loops",
)

ENRICHED["Boucle for"] = _lesson(
    intro=(
        "La boucle for classique combine initialisation, condition et mise à jour en une ligne d'en-tête. "
        "for-in parcourt les éléments d'un Iterable sans index explicite. "
        "C'est l'outil standard pour répéter n fois ou parcourir une List de notes ou de modules."
    ),
    analogy=(
        "Compter les tours de piste : « départ i=0, continue tant que i<10, ajoute 1 à chaque tour » — "
        "le compteur est visible et contrôlé."
    ),
    definition=(
        "for (init; condition; update) { corps } ou for (final element in iterable) { corps }."
    ),
    definitions=[
        {"term": "Init", "definition": "Exécutée une fois avant la première itération (souvent var i = 0)."},
        {"term": "for-in", "definition": "Itération sur chaque élément d'une collection Iterable."},
        {"term": "Off-by-one", "definition": "Erreur classique < vs <= dans le nombre de tours."},
    ],
    explanation=(
        "dart.dev/language/loops : for (var i = 0; i < items.length; i++) utilise l'index. "
        "for (final item in items) évite les erreurs d'index. "
        "List.generate(n, (i) => ...) crée une liste en Flutter à partir d'un for conceptuel. "
        "Calcule sur papier le nombre de tours pour l'examen. "
        "La variable de for-in est final dans le corps — pas de réassignation de l'élément courant."
    ),
    code=(
        "void main() {\n"
        "  for (var i = 0; i < 4; i++) {\n"
        "    print('Tour compté: $i');\n"
        "  }\n\n"
        "  final modules = ['M1', 'M2', 'M3'];\n"
        "  for (final code in modules) {\n"
        "    print('Étude $code');\n"
        "  }\n"
        "}\n"
    ),
    extra_code=(
        "void main() {\n"
        "  final widgetsCount = 3;\n"
        "  final labels = List<String>.generate(\n"
        "    widgetsCount,\n"
        "    (index) => 'Leçon ${index + 1}',\n"
        "  );\n"
        "  for (final label in labels) {\n"
        "    print(label);\n"
        "  }\n"
        "}\n"
    ),
    lines=[
        ("for (var i = 0; i < 4; i++)", "0,1,2,3 — quatre itérations."),
        ("for (final code in modules)", "Parcours sans index."),
        ("List.generate(..., (index) =>", "Pattern Flutter/Dart pour listes indexées."),
        ("i++", "Mise à jour — évite boucle infinie."),
    ],
    errors=[
        "Oublier i++ dans for (var i = 0; i < n; i++) → boucle infinie.",
        "Utiliser i <= length au lieu de i < length sur List (index hors borne).",
        "Modifier la collection pendant for-in sans copie ou iterator safe.",
        "Déclarer i hors boucle puis le réutiliser par confusion de portée.",
    ],
    practices=[
        "Préfère for-in pour parcours simple de List.",
        "for indexé quand tu as besoin de i ou de l'élément voisin.",
        "Nomme length une fois si utilisé plusieurs fois.",
        "Vérifie 0..length-1 pour les indices valides.",
    ],
    question="Combien de tours pour for (var i = 0; i < 3; i++) ?",
    source="https://dart.dev/language/loops",
)

ENRICHED["Boucle while"] = _lesson(
    intro=(
        "while répète son corps tant que la condition booléenne est true, en testant avant chaque tour. "
        "Si la condition est false dès le début, le corps ne s'exécute jamais. "
        "Convient quand le nombre d'itérations dépend d'un événement (retry, lecture jusqu'à sentinelle)."
    ),
    analogy=(
        "Rester debout dans la file tant qu'il reste des personnes devant toi — "
        "si la file est déjà vide, tu n'attends pas du tout."
    ),
    definition=(
        "while (condition) { corps } : boucle pré-testée ; zéro ou plusieurs itérations."
    ),
    definitions=[
        {"term": "Pré-test", "definition": "La condition est évaluée avant chaque entrée dans le corps."},
        {"term": "Boucle infinie", "definition": "Condition toujours true sans mise à jour interne — bug critique."},
        {"term": "Sentinelle", "definition": "Valeur indiquant la fin d'une série (ex. -1) dans while."},
    ],
    explanation=(
        "dart.dev/language/loops : var attempts = 0; while (attempts < 3) { ...; attempts++; }. "
        "Chaque variable modifiée dans le corps doit progresser vers false. "
        "while (stdin.readLineSync() != 'quit') pour boucle lecture console. "
        "En Flutter, while est rare dans build() ; préfère Streams ou state machine. "
        "Compare avec do-while quand au moins un passage est obligatoire."
    ),
    code=(
        "void main() {\n"
        "  var tentatives = 0;\n"
        "  const max = 3;\n"
        "  while (tentatives < max) {\n"
        "    print('Connexion tentative ${tentatives + 1}');\n"
        "    tentatives++;\n"
        "  }\n"
        "  print('Fin — tentatives: $tentatives');\n"
        "}\n"
    ),
    extra_code=(
        "void main() {\n"
        "  var puissance = 1;\n"
        "  while (puissance < 1000) {\n"
        "    print(puissance);\n"
        "    puissance *= 2;\n"
        "  }\n"
        "}\n"
    ),
    lines=[
        ("while (tentatives < max)", "Condition vérifiée avant chaque tour."),
        ("tentatives++;", "Progression vers la fin de boucle."),
        ("puissance *= 2", "Corps modifie l'état testé par while."),
    ],
    errors=[
        "Oublier d'incrémenter la variable dans le corps (boucle infinie).",
        "Condition qui ne devient jamais false.",
        "Confondre while (0 tours) et do-while (1 tour minimum).",
        "Mettre une affectation = dans la condition par erreur.",
    ],
    practices=[
        "Vérifie que la condition peut devenir false sur papier.",
        "Initialise les compteurs avant le while.",
        "Préfère for si le nombre de tours est connu à l'avance.",
        "Extrais une bool isRunning pour clarifier.",
    ],
    question="Combien de tours si i vaut 5 dès le départ dans while (i < 3) ?",
    source="https://dart.dev/language/loops",
)

ENRICHED["Boucle do while"] = _lesson(
    intro=(
        "do { corps } while (condition); exécute le corps au moins une fois, puis évalue la condition. "
        "La différence clé avec while : le test arrive après le corps. "
        "Utile pour menu console ou validation où une première action est obligatoire."
    ),
    analogy=(
        "Goûter la soupe une première fois avant de décider si tu en reprends — "
        "l'action précède la question « encore ? »."
    ),
    definition=(
        "do-while : boucle post-testée avec point-virgule obligatoire après while (condition)."
    ),
    definitions=[
        {"term": "Post-test", "definition": "Condition évaluée après chaque exécution complète du corps."},
        {"term": "Au moins une fois", "definition": "Propriété garantie du do-while même si condition initialement false."},
        {"term": "Point-virgule final", "definition": "while (cond); termine la instruction do-while."},
    ],
    explanation=(
        "dart.dev/language/loops montre do { read(); } while (!valid); "
        "Syntaxe : do { ... } while (i < 3); — ne pas oublier le ;. "
        "Si la condition est false après le premier corps, la boucle s'arrête (exactement 1 tour). "
        "Rare en Flutter UI synchrone ; plus courant en algorithmique exercices et CLI. "
        "Choisis do-while seulement lorsque la spécification exige « minimum une exécution »."
    ),
    code=(
        "void main() {\n"
        "  var choix = 0;\n"
        "  do {\n"
        "    print('Menu: 1=Quiz 2=Quitter (choix simulé $choix)');\n"
        "    choix++;\n"
        "  } while (choix < 2);\n"
        "}\n"
    ),
    extra_code=(
        "void main() {\n"
        "  var n = 10;\n"
        "  do {\n"
        "    print('Valeur: $n');\n"
        "    n = n ~/ 2;\n"
        "  } while (n > 0);\n"
        "  print('Terminé');\n"
        "}\n"
    ),
    lines=[
        ("do {", "Début du corps — exécuté avant le test."),
        ("} while (choix < 2);", "Test postérieur + ; obligatoire."),
        ("n = n ~/ 2", "Corps modifie n avant re-test."),
    ],
    errors=[
        "Oublier le point-virgule après while (condition).",
        "Utiliser do-while par habitude quand while suffit.",
        "Condition jamais false après mise à jour incorrecte.",
        "Oublier les accolades sur corps multi-lignes.",
    ],
    practices=[
        "Justifie explicitement pourquoi « au moins une fois » est requis.",
        "Compare le nombre de tours while vs do-while sur le même snippet.",
        "Teste le cas condition false dès la première évaluation post-corps.",
        "Documente le ; final pour éviter erreurs de copie examen.",
    ],
    question="Quelle est la différence essentielle entre while et do-while ?",
    source="https://dart.dev/language/loops",
)

ENRICHED["break et continue"] = _lesson(
    intro=(
        "break quitte immédiatement la boucle (ou switch) la plus interne. continue saute le reste du tour "
        "courant et passe à l'itération suivante. Ils affinent le contrôle quand une condition spéciale "
        "apparaît au milieu d'un parcours (élément trouvé, valeur à ignorer)."
    ),
    analogy=(
        "break : quitter la file d'attente dès que tu obtiens ton ticket. "
        "continue : passer au client suivant sans traiter celui qui n'a pas le bon formulaire."
    ),
    definition=(
        "break : sortie de la structure itérative ou switch englobante. "
        "continue : fin prématurée de l'itération courante, passage à la suivante."
    ),
    definitions=[
        {"term": "break", "definition": "Mot-clé terminant la boucle ou le switch actif."},
        {"term": "continue", "definition": "Mot-clé passant directement au test/incrément de la boucle."},
        {"term": "Label", "definition": "Optionnel en Dart pour break externe (rare en niveau débutant)."},
    ],
    explanation=(
        "dart.dev/language/loops autorise break et continue dans for, while, do-while. "
        "Dans for (var i = 0; i < 10; i++) { if (i == 5) break; } s'arrête à i==5 avant print si break en début. "
        "if (i.isEven) continue; saute les pairs. "
        "En switch Dart 3, la sémantique des cases a évolué ; pour les boucles, le comportement reste classique. "
        "Trop de break nuit à la lisibilité ; parfois une méthode bool ou where est plus clair."
    ),
    code=(
        "void main() {\n"
        "  for (var i = 0; i < 6; i++) {\n"
        "    if (i == 2) continue;\n"
        "    if (i == 5) break;\n"
        "    print(i);\n"
        "  }\n"
        "}\n"
    ),
    extra_code=(
        "void main() {\n"
        "  final nums = [3, 7, 11, 14];\n"
        "  var cible = -1;\n"
        "  for (var i = 0; i < nums.length; i++) {\n"
        "    if (nums[i] > 10) {\n"
        "      cible = i;\n"
        "      break;\n"
        "    }\n"
        "  }\n"
        "  print('Premier index > 10 : $cible');\n"
        "}\n"
    ),
    lines=[
        ("if (i == 2) continue;", "Saute l'affichage pour i==2."),
        ("if (i == 5) break;", "Sort de la boucle avant i==5 affiché."),
        ("break dans recherche", "Arrêt dès qu'une condition de succès est atteinte."),
    ],
    errors=[
        "Utiliser break en dehors d'une boucle ou switch.",
        "Penser que continue termine toute la boucle (seulement le tour courant).",
        "Abuser de break rendant le flux difficile à suivre.",
        "Oublier de mettre à jour le compteur avant continue si nécessaire.",
    ],
    practices=[
        "Commente pourquoi tu breaks (objectif métier).",
        "Envisage une fonction avec return early plutôt qu'une boucle complexe.",
        "Teste sur papier la liste des i effectivement imprimés.",
        "Pour filtrer, préfère where sur une collection.",
    ],
    question="Que affiche la boucle du premier exemple pour les valeurs de i (avec continue sur 2 et break sur 5) ?",
    source="https://dart.dev/language/loops",
)

# ─── Module 4 : Fonctions ───────────────────────────────────────────────────

ENRICHED["Déclaration d'une fonction"] = _lesson(
    intro=(
        "Une fonction regroupe des instructions sous un nom réutilisable. En Dart, toute fonction a une signature "
        "(nom, paramètres optionnels, type de retour) et un corps entre accolades ou une expression fléchée. "
        "Les fonctions sont des objets de première classe : tu peux les stocker dans des variables."
    ),
    analogy=(
        "Une recette nommée « préparerThé » : tant que tu suis les mêmes étapes avec les mêmes ingrédients, "
        "tu obtiens le même type de résultat, sans réécrire la recette entière."
    ),
    definition=(
        "Fonction : bloc nommé optionnellement typé en retour, acceptant zéro ou plusieurs paramètres, "
        "invoqué par son identifiant suivi de parenthèses."
    ),
    definitions=[
        {"term": "Signature", "definition": "Nom + liste des paramètres + type de retour déclaré."},
        {"term": "Corps", "definition": "Bloc { statements } ou expression => pour les fonctions fléchées."},
        {"term": "Top-level function", "definition": "Fonction définie en dehors d'une classe, visible dans la bibliothèque."},
    ],
    explanation=(
        "dart.dev/language/functions montre int add(int a, int b) { return a + b; } et les formes fléchées. "
        "void main() déclare qu'aucune valeur de retour n'est attendue par l'appelant. "
        "Omettre return sur une fonction non-void provoque une erreur d'analyse (sauf chemin impossible). "
        "Les fonctions locales dans une autre fonction sont possibles (closures). "
        "Factorise la logique répétée ; main ne devrait pas tout contenir."
    ),
    code=(
        "double moyenne(int a, int b) {\n"
        "  return (a + b) / 2;\n"
        "}\n\n"
        "void afficherResultat(String titre, double val) {\n"
        "  print('$titre : $val');\n"
        "}\n\n"
        "void main() {\n"
        "  afficherResultat('Moyenne', moyenne(14, 16));\n"
        "}\n"
    ),
    extra_code=(
        "int fib(int n) {\n"
        "  if (n <= 1) return n;\n"
        "  return fib(n - 1) + fib(n - 2);\n"
        "}\n\n"
        "void main() {\n"
        "  print(fib(6));\n"
        "}\n"
    ),
    lines=[
        ("double moyenne(int a, int b)", "Type de retour + nom + paramètres typés."),
        ("return (a + b) / 2;", "Renvoie un double compatible."),
        ("void afficherResultat(...)", "void = pas de valeur utile retournée."),
        ("moyenne(14, 16)", "Appel avec arguments positionnels."),
    ],
    errors=[
        "Oublier return dans une fonction déclarée int/double/String.",
        "Déclarer un type de retour incompatible avec return.",
        "Appeler une fonction avant sa déclaration dans le même fichier (OK en Dart top-level).",
        "Confondre nom de fonction et nom de variable au même scope.",
    ],
    practices=[
        "Une fonction = une responsabilité claire.",
        "Nom en camelCase verbe + complément (calculerMoyenne).",
        "Type de retour explicite sur les API publiques.",
        "Teste avec des valeurs limites (0, négatifs).",
    ],
    question="Quelle est la différence entre déclarer void log() et int log() ?",
    source="https://dart.dev/language/functions",
)

ENRICHED["Paramètres, Arguments, Valeurs de retour, Fonctions void"] = _lesson(
    intro=(
        "Les paramètres sont les emplacements définis dans la signature ; les arguments sont les valeurs "
        "fournies à l'appel. return (ou =>) transmet une valeur de retour ; void signale l'absence de résultat "
        "utile. Ces quatre notions sont le vocabulaire standard des corrections d'examen sur les fonctions."
    ),
    analogy=(
        "Paramètres = cases vides sur un bon de commande. Arguments = ce que le client écrit. "
        "Retour = le plat servi. void = le serveur exécute une action sans te remettre un objet."
    ),
    definition=(
        "Paramètre : variable formelle. Argument : expression réelle à l'invocation. "
        "Valeur de retour : sortie typée. void : fonction dont le retour n'est pas exploité."
    ),
    definitions=[
        {"term": "Paramètre", "definition": "Identifiant dans la déclaration de la fonction."},
        {"term": "Argument", "definition": "Expression passée lors de l'appel fun(arg)."},
        {"term": "return", "definition": "Termine la fonction et renvoie une valeur au type déclaré."},
    ],
    explanation=(
        "int mult(int x, int y) => x * y; — x,y paramètres ; mult(3,4) passe arguments 3 et 4. "
        "Le résultat 12 peut être stocké : final r = mult(3,4);. "
        "void log(String msg) { print(msg); } — l'appel log('hi'); ne doit pas être utilisé comme expression. "
        "main est void car le runtime ne consomme pas de valeur de retour du programme. "
        "Une fonction peut avoir plusieurs return (garde-fous) si les chemins sont cohérents avec le type."
    ),
    code=(
        "int cube(int n) => n * n * n;\n\n"
        "void trace(String etape) {\n"
        "  print('[TRACE] $etape');\n"
        "}\n\n"
        "void main() {\n"
        "  trace('début');\n"
        "  final v = cube(3);\n"
        "  trace('résultat $v');\n"
        "}\n"
    ),
    extra_code=(
        "String? premierMot(String phrase) {\n"
        "  final parts = phrase.trim().split(' ');\n"
        "  if (parts.isEmpty) return null;\n"
        "  return parts.first;\n"
        "}\n\n"
        "void main() {\n"
        "  print(premierMot('  Examen Flutter '));\n"
        "}\n"
    ),
    lines=[
        ("int cube(int n)", "Paramètre n de type int."),
        ("cube(3)", "Argument littéral 3."),
        ("final v = cube(3);", "Capture de la valeur de retour."),
        ("void trace(...)", "Pas de valeur à capturer après l'appel."),
    ],
    errors=[
        "Confondre paramètre et argument dans la réponse orale.",
        "Écrire final x = log('a'); sur une fonction void.",
        "Nombre ou ordre d'arguments incorrects.",
        "Oublier return sur un chemin d'une fonction non-void.",
    ],
    practices=[
        "Répète la distinction paramètre/argument à voix haute.",
        "Utilise void pour les effets (print, sauvegarde).",
        "Retourne des valeurs pour les calculs purs.",
        "Documente le type de retour nullable avec ? si null possible.",
    ],
    question="Dans greet('Awa'), que représente 'Awa' : paramètre ou argument ?",
    source="https://dart.dev/language/functions",
)

ENRICHED["Paramètres"] = _lesson(
    intro=(
        "Les paramètres sont les noms typés déclarés entre parenthèses dans la signature d'une fonction. "
        "Ils définissent quelles données la fonction attend, sans être les valeurs concrètes. "
        "Bien les nommer clarifie l'appel et évite les confusions à l'examen oral paramètre vs argument."
    ),
    analogy=(
        "Les colonnes « nom » et « quantité » sur un bon de commande vierge — "
        "ce ne sont pas encore les réponses du client."
    ),
    definition=(
        "Paramètre : identifiant local de la fonction créé à chaque appel et initialisé par l'argument correspondant."
    ),
    definitions=[
        {"term": "Signature", "definition": "Nom de fonction + liste des paramètres + type de retour."},
        {"term": "Paramètre positionnel", "definition": "Passé par ordre à l'appel, sans nom."},
        {"term": "Paramètre typé", "definition": "Déclaration int score limitant les valeurs acceptées."},
    ],
    explanation=(
        "dart.dev/language/functions : int somme(int a, int b) déclare deux paramètres int. "
        "Ils existent seulement pendant l'exécution de la fonction. "
        "Les paramètres peuvent être final implicitement (non réassignés en Dart moderne selon règle). "
        "Le nombre et l'ordre des paramètres positionnels sont contractuels. "
        "Flutter widgets déclarent des paramètres nommés dans des constructeurs."
    ),
    code=(
        "int perimetreRectangle(int largeur, int hauteur) {\n"
        "  return 2 * (largeur + hauteur);\n"
        "}\n\n"
        "void main() {\n"
        "  print(perimetreRectangle(4, 5));\n"
        "}\n"
    ),
    extra_code=(
        "String formatNote(int valeur, int sur) {\n"
        "  return '$valeur/$sur';\n"
        "}\n\n"
        "void main() {\n"
        "  print(formatNote(14, 20));\n"
        "}\n"
    ),
    lines=[
        ("int largeur, int hauteur", "Deux paramètres positionnels typés."),
        ("perimetreRectangle(4, 5)", "Arguments 4 et 5 liés à largeur et hauteur."),
        ("return 2 * (largeur + hauteur)", "Corps utilise les paramètres comme variables locales."),
    ],
    errors=[
        "Confondre paramètre (déclaration) et argument (appel).",
        "Déclarer trop de paramètres positionnels du même type (confusion d'ordre).",
        "Oublier de typer un paramètre en API publique.",
        "Réutiliser un nom de paramètre qui masque un champ de classe sans this.",
    ],
    practices=[
        "Noms explicites : largeur pas w sauf contexte math.",
        "Limite à 3–4 paramètres positionnels avant nommés.",
        "Documente les unités dans le nom (seuilEnPoints).",
        "Répète la définition orale : paramètre = emplacement formel.",
    ],
    question="Dans int add(int a, int b), que sont a et b ?",
    source="https://dart.dev/language/functions",
)

ENRICHED["Arguments"] = _lesson(
    intro=(
        "Les arguments sont les expressions évaluées passées lors de l'appel fun(arg1, arg2). "
        "Ils doivent correspondre en type, ordre ou nom aux paramètres déclarés. "
        "Une erreur d'argument est parmi les premières détectées par l'analyseur Dart."
    ),
    analogy=(
        "Les réponses remplies sur le bon de commande : « 2 pizzas », « livraison 18h » — "
        "les valeurs réelles pour chaque colonne du formulaire."
    ),
    definition=(
        "Argument : valeur ou référence fournie à l'invocation pour initialiser un paramètre."
    ),
    definitions=[
        {"term": "Appel de fonction", "definition": "Expression nom(args) déclenchant l'exécution du corps."},
        {"term": "Argument nommé", "definition": "Passage identifiant: valeur pour un paramètre nommé."},
        {"term": "Argument positionnel", "definition": "Valeur passée selon la position dans la liste."},
    ],
    explanation=(
        "dart.dev/language/functions : greet('Awa') — 'Awa' est l'argument du paramètre name. "
        "Les expressions comme 2+3 ou variables sont évaluées avant passage. "
        "Les arguments nommés imposent le label : show(id: 1). "
        "required force la présence à l'appel. "
        "Trop peu ou trop d'arguments → erreur de compilation."
    ),
    code=(
        "void afficherScore(String eleve, int score) {\n"
        "  print('$eleve : $score/20');\n"
        "}\n\n"
        "void main() {\n"
        "  const nom = 'Fatou';\n"
        "  final note = 16;\n"
        "  afficherScore(nom, note);\n"
        "}\n"
    ),
    extra_code=(
        "void config({required String mode, bool debug = false}) {\n"
        "  print('Mode $mode, debug=$debug');\n"
        "}\n\n"
        "void main() {\n"
        "  config(mode: 'revision', debug: true);\n"
        "}\n"
    ),
    lines=[
        ("afficherScore(nom, note)", "Arguments positionnels dans le même ordre que les paramètres."),
        ("const nom = 'Fatou'", "Argument peut provenir d'une variable."),
        ("config(mode: 'revision', debug: true)", "Arguments nommés avec étiquettes."),
    ],
    errors=[
        "Inverser l'ordre de deux arguments positionnels du même type.",
        "Oublier un argument required nommé.",
        "Passer un String quand un int est attendu.",
        "Appeler une fonction comme une variable sans parenthèses.",
    ],
    practices=[
        "Vérifie ordre et types à chaque appel.",
        "Utilise arguments nommés pour APIs à nombreux bool.",
        "Extrait expressions complexes en variables avant l'appel.",
        "Lis les messages « Too many/few positional arguments ».",
    ],
    question="Dans greet('Awa'), 'Awa' est-il un paramètre ou un argument ?",
    source="https://dart.dev/language/functions",
)

ENRICHED["Valeurs de retour"] = _lesson(
    intro=(
        "Une fonction non-void produit une valeur de retour via return ou la syntaxe =>. "
        "L'appelant peut stocker ce résultat dans une variable ou le passer à une autre fonction. "
        "Les types de retour doivent être cohérents sur tous les chemins d'exécution."
    ),
    analogy=(
        "Déposer des ingrédients à la boulangerie et récupérer un pain cuit — "
        "le produit retourné est exploitable après l'appel."
    ),
    definition=(
        "Valeur de retour : expression fournie par return ou =>, typée par le type de retour déclaré."
    ),
    definitions=[
        {"term": "return", "definition": "Termine immédiatement la fonction et renvoie une valeur."},
        {"term": "Type de retour", "definition": "int, String, bool, Future<T>, etc. avant le nom de fonction."},
        {"term": "Expression body", "definition": "=> expression comme retour implicite unique."},
    ],
    explanation=(
        "dart.dev/language/functions : int cube(int n) => n * n * n; retourne int. "
        "final v = cube(3); exploite le retour. "
        "Chaque branche d'une fonction non-void doit retourner ou throw. "
        "null possible si type String? déclaré. "
        "Évite les effets de bord cachés dans les fonctions censées calculer."
    ),
    code=(
        "int maximum(int a, int b) {\n"
        "  if (a >= b) return a;\n"
        "  return b;\n"
        "}\n\n"
        "void main() {\n"
        "  final m = maximum(14, 11);\n"
        "  print('Max: $m');\n"
        "}\n"
    ),
    extra_code=(
        "double moyenne(List<int> notes) {\n"
        "  if (notes.isEmpty) return 0;\n"
        "  final somme = notes.reduce((a, b) => a + b);\n"
        "  return somme / notes.length;\n"
        "}\n\n"
        "void main() {\n"
        "  print(moyenne([12, 14, 16]));\n"
        "}\n"
    ),
    lines=[
        ("return a;", "Sortie anticipée avec valeur int."),
        ("final m = maximum(14, 11);", "Capture de la valeur de retour."),
        ("=> n * n * n", "Forme fléchée = une expression retournée."),
        ("if (notes.isEmpty) return 0;", "Retour sur garde-fou."),
    ],
    errors=[
        "Oublier return sur un chemin d'une fonction int.",
        "Déclarer int mais return 'texte'.",
        "Ignorer le résultat d'une fonction pure utile.",
        "return après du code mort inatteignable mal organisé.",
    ],
    practices=[
        "Une fonction pure retourne un résultat, ne print pas pour calculer.",
        "Type de retour explicite sur API publiques.",
        "Garde-fous en début de fonction avec return early.",
        "Teste tous les chemins de return à l'examen.",
    ],
    question="Que se passe-t-il si une fonction int oublie return sur un chemin ?",
    source="https://dart.dev/language/functions",
)

ENRICHED["Fonctions void"] = _lesson(
    intro=(
        "void indique qu'aucune valeur exploitable n'est retournée à l'appelant. "
        "main() est l'exemple universel : le runtime démarre le programme sans consommer un résultat. "
        "Les fonctions void effectuent des actions : affichage, journalisation, navigation UI."
    ),
    analogy=(
        "Envoyer un SMS de confirmation : l'action est faite, tu ne reçois pas un « objet » "
        "à stocker dans une variable comme un calcul de prix."
    ),
    definition=(
        "Fonction void : type de retour signifiant l'absence de valeur de retour utile pour l'expression appelante."
    ),
    definitions=[
        {"term": "void", "definition": "Mot-clé de type de retour pour effets sans valeur."},
        {"term": "Effet de bord", "definition": "Modification d'état ou I/O (print, réseau) lors de l'appel."},
        {"term": "Future<void>", "definition": "Asynchrone terminant sans valeur utile mais avec complétion."},
    ],
    explanation=(
        "dart.dev/language/functions : void log(String msg) { print(msg); } — ne pas écrire final x = log('a');. "
        "Les callbacks onPressed: () {} en Flutter sont souvent void ou void Function(). "
        "Distinction : calculer (retour) vs agir (void). "
        "Une fonction void peut quand même return; sans valeur pour sortir tôt. "
        "async void existe mais est déconseillé hors handlers UI — préfère Future<void>."
    ),
    code=(
        "void afficherBanniere(String titre) {\n"
        "  print('=== $titre ===');\n"
        "}\n\n"
        "void main() {\n"
        "  afficherBanniere('Examen 14 déc. 2026');\n"
        "  // Pas de capture : afficherBanniere(...) n'est pas une expression int\n"
        "}\n"
    ),
    extra_code=(
        "void verifierScore(int score) {\n"
        "  if (score < 0) {\n"
        "    print('Score invalide');\n"
        "    return;\n"
        "  }\n"
        "  print('Score enregistré: $score');\n"
        "}\n\n"
        "void main() {\n"
        "  verifierScore(14);\n"
        "}\n"
    ),
    lines=[
        ("void afficherBanniere", "Déclaration sans valeur de retour utile."),
        ("afficherBanniere('...');", "Instruction d'appel, pas dans une affectation."),
        ("return;", "Sortie anticipée sans valeur dans void."),
    ],
    errors=[
        "Affecter le résultat d'un appel void à une variable.",
        "Déclarer void alors qu'un calcul doit être renvoyé.",
        "Confondre void et null return sur String?.",
        "Oublier que main ne retourne pas int comme en C.",
    ],
    practices=[
        "void pour I/O et mutations d'état UI.",
        "Retourne des valeurs pour la logique testable unitairement.",
        "Nomme les void avec un verbe d'action (afficher, sauvegarder).",
        "Explique à l'oral pourquoi main est void.",
    ],
    question="Peut-on écrire final r = print('ok'); comme pour une fonction int ?",
    source="https://dart.dev/language/functions",
)

ENRICHED["Paramètres optionnels, Paramètres nommés, Fonctions fléchées"] = _lesson(
    intro=(
        "Dart offre des paramètres optionnels positionnels entre crochets [] ou nommés entre accolades {}. "
        "Les paramètres nommés supportent required et des valeurs par défaut — pattern dominant dans Flutter "
        "(child:, onPressed:). Les fonctions fléchées => condensent une expression unique en corps."
    ),
    analogy=(
        "Optionnels : garniture au choix sur un sandwich. Nommés : formulaire avec libellés « sans_gluten: oui ». "
        "Fléchée : formule Excel courte au lieu d'un tableau entier."
    ),
    definition=(
        "Optionnel positionnel [Type p = def]. Optionnel nommé {Type p = def} ou {required Type p}. "
        "Fonction fléchée : Type nom(params) => expression;"
    ),
    definitions=[
        {"term": "Paramètre nommé", "definition": "Passé à l'appel avec identificateur: valeur."},
        {"term": "required", "definition": "Paramètre nommé obligatoire à l'appel."},
        {"term": "Arrow function", "definition": "Syntaxe => pour corps expression unique."},
    ],
    explanation=(
        "String salut(String nom, [String titre = '']) combine obligatoire et optionnel. "
        "void demo({required int id, bool actif = true}) s'appelle demo(id: 1, actif: false). "
        "=> expr équivaut à { return expr; } pour une expression. "
        "Pas de bloc if complet directement après => sans transformation. "
        "Flutter: ElevatedButton(onPressed: () {}, child: Text('OK')) utilise des closures fléchées."
    ),
    code=(
        "String formater(String nom, [String? suffixe]) {\n"
        "  return suffixe == null ? nom : '$nom $suffixe';\n"
        "}\n\n"
        "void configurer({required String mode, int niveau = 1}) {\n"
        "  print('Mode $mode, niveau $niveau');\n"
        "}\n\n"
        "int carre(int x) => x * x;\n\n"
        "void main() {\n"
        "  print(formater('Dart'));\n"
        "  print(formater('Dart', '2026'));\n"
        "  configurer(mode: 'examen');\n"
        "  print(carre(5));\n"
        "}\n"
    ),
    extra_code=(
        "double aire({required double longueur, required double largeur}) =>\n"
        "    longueur * largeur;\n\n"
        "void main() {\n"
        "  print(aire(longueur: 4, largeur: 2.5));\n"
        "}\n"
    ),
    lines=[
        ("[String? suffixe]", "Paramètre optionnel positionnel."),
        ("{required String mode, int niveau = 1}", "Nommés avec défaut."),
        ("configurer(mode: 'examen')", "Appel avec argument nommé."),
        ("int carre(int x) => x * x;", "Fonction fléchée."),
    ],
    errors=[
        "Oublier le nom lors d'un appel avec paramètres nommés.",
        "Mélanger l'ordre obligatoire sans nommer les optionnels nommés.",
        "Mettre plusieurs statements après => sans bloc.",
        "required sans fournir l'argument à l'appel.",
    ],
    practices=[
        "Nommés dès que plus de deux paramètres du même type.",
        "Valeurs par défaut documentées pour les API.",
        "Fléchées pour fonctions d'une ligne pure.",
        "Imite le style des widgets Flutter dans tes propres fonctions.",
    ],
    question="Comment appelles-tu une fonction avec un paramètre nommé required id ?",
    source="https://dart.dev/language/functions",
)

ENRICHED["Paramètres optionnels"] = _lesson(
    intro=(
        "Un paramètre optionnel peut être omis à l'appel grâce à une valeur par défaut. "
        "En Dart, les optionnels positionnels se déclarent entre crochets [Type nom = defaut] "
        "après les paramètres obligatoires. Flutter et les exercices d'examen testent souvent cette syntaxe."
    ),
    analogy=(
        "Champ facultatif « adresse ligne 2 » sur un formulaire : tu peux le laisser vide "
        "et le service appliquera une valeur par défaut (vide ou standard)."
    ),
    definition=(
        "Paramètre optionnel positionnel : déclaré en [ ] avec défaut, passé sans nom dans l'ordre après les obligatoires."
    ),
    definitions=[
        {"term": "Crochets [ ]", "definition": "Délimitent les paramètres optionnels positionnels en Dart."},
        {"term": "Valeur par défaut", "definition": "Utilisée quand l'appelant n'envoie pas l'argument."},
        {"term": "Paramètre obligatoire", "definition": "Doit toujours recevoir un argument positionnel avant les optionnels."},
    ],
    explanation=(
        "dart.dev/language/functions : String salut(String nom, [String titre = '']) permet salut('Awa') ou salut('Awa', 'Mme'). "
        "Les optionnels positionnels suivent l'ordre : on ne peut pas sauter le premier en passant seulement le second sans nom. "
        "Alternative : paramètres nommés optionnels {int age = 0} plus flexibles. "
        "Documente les défauts pour que l'examen oral soit précis."
    ),
    code=(
        "String bienvenue(String prenom, [String suffixe = '']) {\n"
        "  if (suffixe.isEmpty) return 'Bonjour $prenom';\n"
        "  return 'Bonjour $prenom ($suffixe)';\n"
        "}\n\n"
        "void main() {\n"
        "  print(bienvenue('Moussa'));\n"
        "  print(bienvenue('Awa', 'promo 2026'));\n"
        "}\n"
    ),
    extra_code=(
        "void logEvent(String message, [int niveau = 1]) {\n"
        "  print('[$niveau] $message');\n"
        "}\n\n"
        "void main() {\n"
        "  logEvent('Démarrage');\n"
        "  logEvent('Attention', 2);\n"
        "}\n"
    ),
    lines=[
        ("[String suffixe = '']", "Optionnel avec défaut chaîne vide."),
        ("bienvenue('Moussa')", "Omission — suffixe prend ''."),
        ("bienvenue('Awa', 'promo 2026')", "Deuxième argument positionnel optionnel."),
        ("[int niveau = 1]", "Défaut numérique pour journal."),
    ],
    errors=[
        "Placer les [ ] avant les paramètres obligatoires.",
        "Oublier une valeur par défaut utile (null non implicite pour non-nullable).",
        "Confondre [ ] optionnels positionnels et { } nommés.",
        "Trop d'optionnels positionnels rendant les appels ambigus.",
    ],
    practices=[
        "Préfère paramètres nommés si plusieurs optionnels du même type.",
        "Garde les défauts stables et documentés.",
        "Teste l'appel avec et sans l'argument optionnel.",
        "Limite à 1–2 optionnels positionnels par fonction.",
    ],
    question="Comment déclare-t-on un paramètre optionnel positionnel en Dart ?",
    source="https://dart.dev/language/functions",
)

ENRICHED["Paramètres nommés"] = _lesson(
    intro=(
        "Les paramètres nommés sont déclarés entre accolades {Type nom} et appelés avec identifiant: valeur. "
        "Ils supportent required et des valeurs par défaut — pattern dominant des constructeurs Flutter "
        "(child:, onPressed:, padding:)."
    ),
    analogy=(
        "Formulaire avec libellés explicites : age: 20, ville: 'Bamako' — l'ordre des champs importe moins."
    ),
    definition=(
        "Paramètre nommé : déclaré dans { }, invoqué avec nom: expression, ordre libre à l'appel."
    ),
    definitions=[
        {"term": "Accolades { }", "definition": "Encadrent la liste des paramètres nommés."},
        {"term": "required", "definition": "Force l'appelant à fournir l'argument nommé."},
        {"term": "child:", "definition": "Exemple Flutter d'argument nommé pour widget enfant."},
    ],
    explanation=(
        "dart.dev/language/functions : void creer({required String id, bool actif = true}) "
        "s'appelle creer(id: 'M2', actif: false). "
        "Mélange : paramètres positionnels d'abord, puis nommés. "
        "@required deprecated au profit du mot-clé required. "
        "Les APIs Material utilisent massivement des paramètres nommés pour la lisibilité."
    ),
    code=(
        "void inscrire({required String nom, int module = 1, bool rappel = false}) {\n"
        "  print('$nom — module $module, rappel $rappel');\n"
        "}\n\n"
        "void main() {\n"
        "  inscrire(nom: 'Ibra', module: 3);\n"
        "  inscrire(nom: 'Fatou', rappel: true, module: 2);\n"
        "}\n"
    ),
    extra_code=(
        "class CarteModule {\n"
        "  const CarteModule({required this.titre, this.sousTitre});\n"
        "  final String titre;\n"
        "  final String? sousTitre;\n"
        "}\n\n"
        "void main() {\n"
        "  const c = CarteModule(titre: 'Dart', sousTitre: 'Types');\n"
        "  print(c.titre);\n"
        "}\n"
    ),
    lines=[
        ("{required String nom, int module = 1}", "Nommé obligatoire + défaut."),
        ("inscrire(nom: 'Ibra', module: 3)", "Appel avec étiquettes."),
        ("CarteModule({required this.titre", "Constructeur Flutter-style."),
    ],
    errors=[
        "Oublier le nom à l'appel pour un paramètre nommé.",
        "Oublier required à l'appel (erreur d'analyse).",
        "Mettre required et une valeur par défaut redondante sans raison.",
        "Inverser positionnels et nommés à la déclaration (positionnels d'abord).",
    ],
    practices=[
        "Nommés dès que 3+ paramètres ou plusieurs bool/String.",
        "Imite ElevatedButton(onPressed: ..., child: ...) dans tes exemples.",
        "Groupe les paramètres related (style Flutter).",
        "Documente les required dans les commentaires de cours.",
    ],
    question="Comment appeler une fonction avec un paramètre nommé required id ?",
    source="https://dart.dev/language/functions",
)

ENRICHED["Fonctions fléchées"] = _lesson(
    intro=(
        "La syntaxe => (arrow) définit une fonction dont le corps est une seule expression évaluée comme retour. "
        "Elle raccourcit les fonctions pures d'une ligne et les callbacks passés à map, where ou onPressed. "
        "dart.dev précise que => expr équivaut à { return expr; }."
    ),
    analogy=(
        "Une formule Excel en une cellule au lieu d'un tableau d'étapes : même résultat, notation compacte."
    ),
    definition=(
        "Fonction fléchée : Type nom(params) => expressionUnique; sans accolades autour du corps."
    ),
    definitions=[
        {"term": "Expression body", "definition": "Corps => limité à une expression, pas un bloc statement."},
        {"term": "Callback", "definition": "Fonction anonyme ou fléchée passée en argument (onTap: () => ...)."},
        {"term": "Closure", "definition": "Fonction fléchée capturant des variables de la portée englobante."},
    ],
    explanation=(
        "dart.dev/language/functions : int double(int x) => x * 2; "
        "Pas de return explicite. "
        "Pour plusieurs instructions, utilise bloc { }. "
        "Les lambdas (x) => x * x dans list.map sont idiomatiques. "
        "Ternaire après => possible : bool pair(int n) => n.isEven; "
        "Évite la complexité illisible — extrais en fonction nommée."
    ),
    code=(
        "int carre(int n) => n * n;\n\n"
        "String label(bool ok) => ok ? 'Réussi' : 'En cours';\n\n"
        "void main() {\n"
        "  print(carre(5));\n"
        "  print(label(true));\n"
        "  final notes = [12, 8, 15];\n"
        "  print(notes.where((n) => n >= 10).toList());\n"
        "}\n"
    ),
    extra_code=(
        "typedef Predicate<T> = bool Function(T value);\n\n"
        "bool tousSuperieurs(List<int> data, int seuil) =>\n"
        "    data.every((n) => n >= seuil);\n\n"
        "void main() {\n"
        "  print(tousSuperieurs([12, 14], 10));\n"
        "}\n"
    ),
    lines=[
        ("int carre(int n) => n * n;", "Retour implicite de l'expression."),
        ("ok ? 'Réussi' : 'En cours'", "Ternaire comme expression unique."),
        ("(n) => n >= 10", "Paramètre anonyme dans where."),
        ("data.every((n) => n >= seuil)", "Callback fléché pour test."),
    ],
    errors=[
        "Mettre plusieurs statements après => sans bloc.",
        "Oublier que => ne convient pas à void multi-ligne.",
        "Imbriquer trop de fléchées anonymes illisibles.",
        "Confondre () {} et () => pour les closures sans retour.",
    ],
    practices=[
        "Fléchées pour fonctions courtes et callbacks.",
        "Blocs classiques pour logique métier longue.",
        "Nomme les fonctions top-level quand réutilisées.",
        "Utilise (e) => avec types inférés en local seulement.",
    ],
    question="Peut-on mettre un bloc if { } complet directement après => ?",
    source="https://dart.dev/language/functions",
)

ENRICHED["Portée des variables"] = _lesson(
    intro=(
        "La portée (scope) détermine où un identifiant est visible. Dart utilise la portée lexicale : "
        "une variable déclarée dans un bloc n'existe pas en dehors. Les paramètres de fonction sont locaux "
        "à cette fonction ; masquer (shadow) un nom extérieur est possible mais déconseillé si confus."
    ),
    analogy=(
        "Une conversation dans une salle de classe : ce qui est dit dedans ne s'entend pas dans le couloir. "
        "Les variables de la salle (bloc) restent privées au bloc."
    ),
    definition=(
        "Portée lexicale : visibilité limitée au bloc délimité par {}, à la fonction ou à la classe déclarante."
    ),
    definitions=[
        {"term": "Variable locale", "definition": "Déclarée dans un bloc ou une fonction, invisible au-delà."},
        {"term": "Shadowing", "definition": "Déclarer un même nom dans un bloc interne masquant l'externe."},
        {"term": "Global / top-level", "definition": "Variable de bibliothèque visible dans tout le fichier importé."},
    ],
    explanation=(
        "dart.dev/language/variables : print(x) hors du bloc où x est déclaré provoque une erreur d'analyse. "
        "Les boucles for (var i...) limitent i au corps de boucle en Dart moderne. "
        "Closures capturent les variables de leur environnement lexical. "
        "Évite les globals pour l'état mutable ; préfère passage de paramètres ou classes. "
        "En examen, on montre souvent un snippet avec une ligne commentée hors scope comme piège."
    ),
    code=(
        "void main() {\n"
        "  final session = 'M4';\n"
        "  if (session == 'M4') {\n"
        "    final detail = 'Fonctions';\n"
        "    print('$session — $detail');\n"
        "  }\n"
        "  // print(detail); // Erreur : detail hors scope\n"
        "}\n"
    ),
    extra_code=(
        "void outer() {\n"
        "  var compteur = 0;\n"
        "  void inner() {\n"
        "    compteur++;\n"
        "    print(compteur);\n"
        "  }\n"
        "  inner();\n"
        "  inner();\n"
        "}\n\n"
        "void main() => outer();\n"
    ),
    lines=[
        ("final detail = 'Fonctions';", "Visible seulement dans le if."),
        ("// print(detail);", "Hors bloc : identifiant non défini."),
        ("void inner() { compteur++; }", "Closure accède au compteur de outer."),
    ],
    errors=[
        "Utiliser une variable de boucle après la boucle si déclarée dans le for.",
        "Croire qu'un paramètre est visible dans toute l'application.",
        "Shadowing involontaire masquant une variable importante.",
        "État global mutable partagé sans contrôle.",
    ],
    practices=[
        "Déclare au plus près de l'usage.",
        "Noms distincts si shadowing nécessaire.",
        "Passe les données via paramètres et retours.",
        "Relis les erreurs « undefined name » comme indices de scope.",
    ],
    question="Pourquoi print(detail) après le bloc if provoque-t-il une erreur ?",
    source="https://dart.dev/language/variables",
)

# ─── Module 5 : Collections ─────────────────────────────────────────────────

ENRICHED["List, Set, Map"] = _lesson(
    intro=(
        "Les collections Dart structurent plusieurs valeurs. List est ordonnée et indexée ; Set garantit "
        "l'unicité des éléments ; Map associe des clés uniques à des valeurs. Ces trois types sont au cœur "
        "des listes d'étudiants, tags et dictionnaires de configuration en Flutter."
    ),
    analogy=(
        "List : rangée de casiers numérotés 0,1,2… Set : liste d'invités sans doublons. "
        "Map : annuaire nom → numéro de téléphone."
    ),
    definition=(
        "List<E> collection ordonnée indexée. Set<E> éléments uniques. Map<K,V> paires clé-valeur."
    ),
    definitions=[
        {"term": "List", "definition": "Iterable indexé ; accès list[i], length, add, remove."},
        {"term": "Set", "definition": "Collection sans doublons ; add ignore les duplicatas."},
        {"term": "Map", "definition": "Lookup par clé ; clés uniques."},
    ],
    explanation=(
        "dart.dev/language/collections : final nums = [1, 2, 3]; final tags = <String>{'dart', 'flutter'}; "
        "final user = {'name': 'Awa', 'score': 14}; ou Map<String, int>. "
        "List permet doublons et ordre d'insertion. Set — utile pour tags uniques. "
        "Map['name'] renvoie nullable si la clé manque. "
        "Typage explicite : List<int>, Set<String>, Map<String, Object?>. "
        "En Flutter, List<Widget> children est omniprésent."
    ),
    code=(
        "void main() {\n"
        "  final notes = <int>[12, 14, 14];\n"
        "  final langages = <String>{'Dart', 'Dart', 'Flutter'};\n"
        "  final etudiant = <String, Object>{'nom': 'Ibra', 'note': 15};\n\n"
        "  print('List index 1: ${notes[1]}');\n"
        "  print('Set taille: ${langages.length}');\n"
        "  print('Map nom: ${etudiant['nom']}');\n"
        "}\n"
    ),
    extra_code=(
        "void main() {\n"
        "  final pairs = <String, int>{'M1': 8, 'M2': 8};\n"
        "  pairs['M3'] = 7;\n"
        "  print(pairs.keys);\n"
        "  print(pairs.values);\n"
        "}\n"
    ),
    lines=[
        ("<int>[12, 14, 14]", "Liste littérale typée, doublons autorisés."),
        ("<String>{'Dart', 'Dart', ...}", "Set — un seul 'Dart' conservé."),
        ("etudiant['nom']", "Accès Map par clé String."),
    ],
    errors=[
        "Indexer un Set (pas d'accès par indice).",
        "Supposer qu'une Map trie ses clés par défaut.",
        "Oublier que Map['absent'] renvoie null.",
        "Mélanger List et Map dans les accès (crochets vs clés).",
    ],
    practices=[
        "Choisis List si l'ordre et l'index comptent.",
        "Set pour unicité ; Map pour associations.",
        "Type les collections génériques explicitement.",
        "Utilise contains / containsKey avant accès sensible.",
    ],
    question="Quelle structure utilises-tu pour garantir l'absence de doublons ?",
    source="https://dart.dev/language/collections",
)

ENRICHED["List"] = _lesson(
    intro=(
        "List<E> est une collection ordonnée indexée à partir de 0, autorisant les doublons. "
        "C'est la structure la plus fréquente pour séquences de notes, noms ou widgets enfants en Flutter. "
        "dart.dev/language/collections documente les littéraux <int>[1,2] et les méthodes add, length, [index]."
    ),
    analogy=(
        "Une rangée de casiers numérotés dans un vestiaire : chaque casier a un numéro et peut contenir "
        "un vêtement ; deux casiers peuvent avoir le même modèle de veste (doublons)."
    ),
    definition=(
        "List : Iterable modifiable (ou fixe si const) avec accès par index int et ordre d'insertion préservé."
    ),
    definitions=[
        {"term": "Index", "definition": "Position int commençant à 0 pour le premier élément."},
        {"term": "Littéral de liste", "definition": "Syntaxe <Type>[e1, e2] ou [e1, e2] avec inférence."},
        {"term": "List.generate", "definition": "Fabrique une List en appelant une fonction pour chaque index."},
    ],
    explanation=(
        "final notes = <int>[12, 14, 16]; notes[1] vaut 14. "
        "add, insert, removeAt mutent la liste si non-final en référence seulement. "
        "List<Widget> children dans Column est un pattern Flutter central. "
        "last, first, isEmpty sont des getters utiles. "
        "RangeError si index < 0 ou >= length."
    ),
    code=(
        "void main() {\n"
        "  final modules = <String>['M1', 'M2', 'M3'];\n"
        "  print('Premier: ${modules.first}');\n"
        "  print('Index 2: ${modules[2]}');\n"
        "  modules.add('M4');\n"
        "  print('Taille: ${modules.length}');\n"
        "}\n"
    ),
    extra_code=(
        "void main() {\n"
        "  final carres = List<int>.generate(4, (i) => i * i);\n"
        "  for (var i = 0; i < carres.length; i++) {\n"
        "    print('i=$i -> ${carres[i]}');\n"
        "  }\n"
        "}\n"
    ),
    lines=[
        ("<String>['M1', 'M2', 'M3']", "Liste typée littérale."),
        ("modules[2]", "Accès au troisième élément (index 2)."),
        ("modules.add('M4')", "Ajout en fin — taille augmente."),
        ("List<int>.generate(4, (i) => i * i)", "0,1,4,9."),
    ],
    errors=[
        "Accéder à list[length] (hors bornes — max index length-1).",
        "Indexer avec un double ou une String.",
        "Modifier une liste const (erreur runtime).",
        "Confondre List (doublons OK) et Set.",
    ],
    practices=[
        "Type explicite List<T> pour clarté examen.",
        "for-in pour parcours ; index quand nécessaire.",
        "Vérifie isNotEmpty avant first/last.",
        "const list pour données immuables en widget.",
    ],
    question="Quel est l'index du premier élément d'une List en Dart ?",
    source="https://dart.dev/language/collections",
)

ENRICHED["Set"] = _lesson(
    intro=(
        "Set<E> stocke des éléments uniques sans doublons. L'ordre d'itération n'est pas le critère principal "
        "(contrairement à List). Idéal pour tags, permissions distinctes ou déduplication de mots-clés Dart/Flutter."
    ),
    analogy=(
        "Liste d'invités à une conférence : chaque personne n'apparaît qu'une fois sur la feuille, "
        "même si on tape deux fois le même nom."
    ),
    definition=(
        "Set : collection d'éléments distincts selon ==, avec add, remove, contains, sans accès par index."
    ),
    definitions=[
        {"term": "Unicité", "definition": "Ajouter un élément déjà présent ne change pas la taille."},
        {"term": "Littéral Set", "definition": "<String>{'a', 'b'} ou {'a', 'b'} selon inférence."},
        {"term": "contains", "definition": "Test membership en O(1) moyen pour HashSet."},
    ],
    explanation=(
        "dart.dev/language/collections : final tags = <String>{'dart', 'flutter', 'dart'}; "
        "length vaut 2. Pas de tags[0] — erreur d'utilisation. "
        "Union/intersection via opérateurs ou méthodes selon besoin. "
        "LinkedHashSet préserve l'ordre d'insertion en pratique Dart. "
        "Choisir Set quand l'unicité métier prime sur l'index."
    ),
    code=(
        "void main() {\n"
        "  final competences = <String>{'Dart', 'Flutter', 'Dart'};\n"
        "  print(competences);\n"
        "  print('Taille unique: ${competences.length}');\n"
        "  print('Contient Flutter: ${competences.contains('Flutter')}');\n"
        "  competences.add('Git');\n"
        "  print(competences);\n"
        "}\n"
    ),
    extra_code=(
        "void main() {\n"
        "  final a = {1, 2, 3};\n"
        "  final b = {3, 4};\n"
        "  print('Union: ${a.union(b)}');\n"
        "  print('Intersection: ${a.intersection(b)}');\n"
        "}\n"
    ),
    lines=[
        ("<String>{'Dart', 'Flutter', 'Dart'}", "Doublon 'Dart' ignoré."),
        ("competences.length", "Compte les éléments distincts."),
        ("contains('Flutter')", "Test d'appartenance."),
        ("a.union(b)", "Ensemble des éléments des deux sets."),
    ],
    errors=[
        "Utiliser un index entier sur un Set.",
        "Attendre un ordre stable comme numérotation de liste.",
        "Oublier que {} peut être Map ou Set — préfixer <Type>{}.",
        "Comparer Set et List avec == sans conversion explicite.",
    ],
    practices=[
        "Set pour tags et IDs uniques.",
        "List si tu as besoin de l'ordre pédagogique fixe.",
        "Typage <String>{} pour éviter ambiguïté Map/Set.",
        "contains avant traitement coûteux par élément.",
    ],
    question="Que se passe-t-il si tu ajoutes deux fois 'dart' dans un Set ?",
    source="https://dart.dev/language/collections",
)

ENRICHED["Map"] = _lesson(
    intro=(
        "Map<K,V> associe chaque clé unique à une valeur — dictionnaire, cache, JSON parsé. "
        "Accès par clé avec map['cle'], add/update via map['nouvelleCle'] = val. "
        "Fondamental pour représenter un étudiant {nom: ..., note: ...} avant les classes dédiées."
    ),
    analogy=(
        "Annuaire téléphonique : le nom (clé) pointe vers un numéro (valeur) ; "
        "deux personnes ne partagent pas la même entrée de nom comme clé primaire."
    ),
    definition=(
        "Map : collection de paires clé-valeur avec clés uniques et lookup par clé en O(1) moyen."
    ),
    definitions=[
        {"term": "Clé", "definition": "Identifiant unique dans la Map (String, int, etc.)."},
        {"term": "Valeur", "definition": "Donnée associée à une clé ; peut être null selon type V."},
        {"term": "containsKey", "definition": "Vérifie la présence d'une clé avant lecture."},
    ],
    explanation=(
        "dart.dev/language/collections : final user = <String, Object>{'name': 'Awa', 'score': 14}; "
        "user['name'] → dynamic/Object selon typage ; Map<String, int> pour scores. "
        "Clé absente : map['x'] renvoie null (attention nullable). "
        "keys, values, entries pour itération. "
        "Map.fromJson après decode en Flutter apps."
    ),
    code=(
        "void main() {\n"
        "  final etudiant = <String, Object>{'nom': 'Awa', 'note': 16};\n"
        "  print('Nom: ${etudiant['nom']}');\n"
        "  print('Note: ${etudiant['note']}');\n"
        "  etudiant['ville'] = 'Bamako';\n"
        "  print(etudiant.keys);\n"
        "}\n"
    ),
    extra_code=(
        "void main() {\n"
        "  final scores = <String, int>{'module1': 14, 'module2': 12};\n"
        "  if (scores.containsKey('module3')) {\n"
        "    print(scores['module3']);\n"
        "  } else {\n"
        "    scores['module3'] = 15;\n"
        "  }\n"
        "  for (final e in scores.entries) {\n"
        "    print('${e.key}: ${e.value}');\n"
        "  }\n"
        "}\n"
    ),
    lines=[
        ("<String, Object>{'nom': 'Awa', ...}", "Littéral Map typé."),
        ("etudiant['nom']", "Lecture par clé String."),
        ("etudiant['ville'] = 'Bamako'", "Insertion ou mise à jour."),
        ("scores.entries", "Parcours paires clé-valeur."),
    ],
    errors=[
        "Confondre Map et List (clé vs index entier strict).",
        "Supposer map['absent'] != null sans vérification.",
        "Utiliser {} sans type et créer une Map par surprise au lieu d'un Set.",
        "Types de clé hétérogènes sans Map<Object, Object> explicite.",
    ],
    practices=[
        "Typage Map<String, int> ou modèles de classe au-delà du POC.",
        "containsKey / putIfAbsent pour valeurs par défaut.",
        "Itère entries quand tu as besoin des deux clé et valeur.",
        "Documente les clés JSON en commentaire pour Flutter APIs.",
    ],
    question="Comment lire la valeur associée à la clé 'name' dans une Map user ?",
    source="https://dart.dev/language/collections",
)

ENRICHED["Ajout et suppression d'éléments"] = _lesson(
    intro=(
        "Les collections mutables exposent add, addAll, remove, removeAt, clear, ainsi que putIfAbsent "
        "pour les Map. Comprendre la différence entre supprimer par valeur et par index évite les bugs "
        "sur les listes de notes ou de widgets dynamiques."
    ),
    analogy=(
        "Modifier un panier d'achats : ajouter un article, retirer un produit par nom, ou vider le panier."
    ),
    definition=(
        "Mutation de collection : modification du contenu (taille ou paires) sans changer la référence si final."
    ),
    definitions=[
        {"term": "add", "definition": "Ajoute un élément en fin de List ou dans un Set."},
        {"term": "removeAt", "definition": "Supprime l'élément à l'index donné dans une List."},
        {"term": "clear", "definition": "Vide entièrement la collection."},
    ],
    explanation=(
        "api.dart.dev List : list.add(4); list.remove(2); list.removeAt(0); "
        "Set : set.add('x'); set.remove('x'); Map : map.remove('key'); map['k']=v pour upsert. "
        "final data = <int>[]; — la référence data est final mais le contenu change. "
        "const [1,2] est immuable : add lèverait une erreur. "
        "Vérifie isNotEmpty avant removeAt(0)."
    ),
    code=(
        "void main() {\n"
        "  final panier = <String>['Dart', 'Flutter'];\n"
        "  panier.add('Widget');\n"
        "  panier.remove('Dart');\n"
        "  print(panier);\n\n"
        "  final scores = <String, int>{'Awa': 14};\n"
        "  scores['Moussa'] = 12;\n"
        "  scores.remove('Awa');\n"
        "  print(scores);\n"
        "}\n"
    ),
    extra_code=(
        "void main() {\n"
        "  final todos = <String>['Réviser', 'Quiz'];\n"
        "  todos.removeAt(0);\n"
        "  todos.addAll(['Examen', 'Repos']);\n"
        "  print(todos);\n"
        "}\n"
    ),
    lines=[
        ("panier.add('Widget')", "Ajout en fin de List."),
        ("panier.remove('Dart')", "Suppression par valeur (première occurrence)."),
        ("scores['Moussa'] = 12", "Insertion ou mise à jour en Map."),
        ("todos.removeAt(0)", "Suppression par position."),
    ],
    errors=[
        "removeAt sur une liste vide.",
        "Modifier une collection const.",
        "Confondre remove (valeur) et removeAt (index).",
        "Oublier que remove renvoie bool (succès ou non).",
    ],
    practices=[
        "Vérifie length avant removeAt.",
        "Utilise final pour la référence, mutable si besoin métier.",
        "Préfère des méthodes explicites plutôt que manipulation ad hoc.",
        "Loggue après mutation en phase de debug.",
    ],
    question="Quelle méthode supprime l'élément à l'index 0 d'une List ?",
    source="https://api.dart.dev/stable/dart-core/List-class.html",
)

ENRICHED["Parcours des collections"] = _lesson(
    intro=(
        "Parcourir une collection, c'est appliquer une logique à chaque élément ou paire clé-valeur. "
        "for-in est le style le plus lisible sur les Iterable ; l'index manuel convient quand tu as besoin "
        "de la position ou de modifier par indice."
    ),
    analogy=(
        "Faire l'appel dans une classe : for-in lit chaque prénom ; l'index sert si tu notes la place à la fenêtre."
    ),
    definition=(
        "Itération : for (var e in iterable), forEach, ou boucle indexée for (var i=0; i<list.length; i++)."
    ),
    definitions=[
        {"term": "for-in", "definition": "Boucle sur chaque élément d'un Iterable sans index explicite."},
        {"term": "forEach", "definition": "Méthode prenant une fonction appliquée à chaque élément."},
        {"term": "entries", "definition": "Propriété Map retournant les paires clé-valeur à parcourir."},
    ],
    explanation=(
        "dart.dev/language/collections recommande for-in pour la clarté. "
        "for (final entry in map.entries) { print('${entry.key} => ${entry.value}'); }. "
        "list.asMap().forEach((i, v) => ...); combine index et valeur. "
        "Ne modifie pas une List pendant un for-in simple (ConcurrentModificationError possible). "
        "Pour Flutter, List.generate(n, (i) => Widget...) construit des enfants."
    ),
    code=(
        "void main() {\n"
        "  final villes = ['Bamako', 'Kayes', 'Ségou'];\n"
        "  for (final v in villes) {\n"
        "    print('Ville: $v');\n"
        "  }\n\n"
        "  final notes = {'Math': 14, 'Info': 16};\n"
        "  for (final e in notes.entries) {\n"
        "    print('${e.key}: ${e.value}');\n"
        "  }\n"
        "}\n"
    ),
    extra_code=(
        "void main() {\n"
        "  final data = [10, 20, 30];\n"
        "  for (var i = 0; i < data.length; i++) {\n"
        "    print('Index $i = ${data[i]}');\n"
        "  }\n"
        "}\n"
    ),
    lines=[
        ("for (final v in villes)", "Parcours for-in standard."),
        ("notes.entries", "Itération clé-valeur sur Map."),
        ("for (var i = 0; i < data.length; i++)", "Parcours indexé."),
    ],
    errors=[
        "Index hors limites (i < length pas <=).",
        "Modifier la taille de la list pendant for-in.",
        "Oublier entries pour parcourir Map proprement.",
        "Confondre clés et valeurs dans la boucle Map.",
    ],
    practices=[
        "for-in par défaut sur Iterable.",
        "Index seulement si nécessaire.",
        "Utilise entries pour les Map.",
        "Extrais le corps de boucle en fonction si long.",
    ],
    question="Comment parcours-tu toutes les paires d'une Map en Dart ?",
    source="https://dart.dev/language/collections",
)

ENRICHED["Méthodes courantes"] = _lesson(
    intro=(
        "Iterable et List exposent des méthodes de haut niveau : contains, length, where, map, fold, "
        "any, every, toList, toSet. Elles favorisent un style déclaratif et sont fréquemment citées "
        "dans les questions sur la manipulation de données."
    ),
    analogy=(
        "Chaîne de production : filtre (where), transformation (map), réduction (fold) — "
        "chaque étape traite le flux sans boucle manuelle verbeuse."
    ),
    definition=(
        "Méthodes Iterable : opérations retournant souvent de nouveaux Iterable (lazy) jusqu'à toList/toSet."
    ),
    definitions=[
        {"term": "where", "definition": "Filtre selon un prédicat bool."},
        {"term": "map", "definition": "Transforme chaque élément en un autre type/valeur."},
        {"term": "fold", "definition": "Agrège toute la collection en une seule valeur accumulée."},
    ],
    explanation=(
        "api.dart.dev Iterable : scores.where((s) => s >= 10).toList(); "
        "noms.map((n) => n.toUpperCase()).toList(); "
        "notes.reduce((a,b)=>a+b) si non vide ; fold pour valeur initiale. "
        "contains, any, every renvoient bool. "
        "where/map ne mutent pas la liste source — elles créent un nouveau flux. "
        "En examen, prédire le contenu après where puis map est un exercice classique."
    ),
    code=(
        "void main() {\n"
        "  final scores = [8, 12, 15, 9];\n"
        "  final admis = scores.where((s) => s >= 10).toList();\n"
        "  final labels = admis.map((s) => 'Note $s').toList();\n"
        "  final total = scores.fold<int>(0, (sum, s) => sum + s);\n"
        "  print(admis);\n"
        "  print(labels);\n"
        "  print('Somme $total, au moins un >=15: ${scores.any((s) => s >= 15)}');\n"
        "}\n"
    ),
    extra_code=(
        "void main() {\n"
        "  final mots = ['dart', 'flutter', 'widget'];\n"
        "  final longs = mots.where((m) => m.length > 5).toSet();\n"
        "  print(longs);\n"
        "}\n"
    ),
    lines=[
        ("where((s) => s >= 10)", "Garde les notes ≥ 10."),
        (".toList()", "Matérialise le résultat lazy en List."),
        ("map((s) => 'Note $s')", "Transforme chaque int en String."),
        ("fold<int>(0, ...)", "Somme avec accumulateur typé."),
    ],
    errors=[
        "Oublier toList() et croire avoir une List modifiable immédiate.",
        "Croire que where modifie la liste d'origine.",
        "reduce sur une liste vide (exception).",
        "Types génériques incorrects dans fold.",
    ],
    practices=[
        "Nomme les callbacks (s) => ou (score) => lisible.",
        "Préfère fold avec valeur initiale plutôt que reduce si vide possible.",
        "Enchaîne avec parcimonie pour la lisibilité.",
        "Teste sur papier un petit jeu de données.",
    ],
    question="where modifie-t-il la List d'origine ? Explique.",
    source="https://api.dart.dev/stable/dart-core/Iterable-class.html",
)

ENRICHED["Manipulation de données"] = _lesson(
    intro=(
        "Manipuler des données, c'est enchaîner lecture, filtrage, transformation et agrégation pour produire "
        "un résultat métier (moyenne, classement, liste d'admis). C'est la synthèse du module collections "
        "pour des scénarios proches de l'examen du 14 décembre."
    ),
    analogy=(
        "Préparer un bulletin de classe : partir des notes brutes, exclure les absents, calculer moyennes, "
        "trier par rang — chaque étape transforme le jeu de données."
    ),
    definition=(
        "Manipulation de données : pipeline sur collections (parse, filter, map, sort, aggregate) "
        "produisant une nouvelle vue ou structure résultat."
    ),
    definitions=[
        {"term": "Pipeline", "definition": "Enchaînement d'opérations sur données immuables ou copiées."},
        {"term": "sort", "definition": "Méthode List triant en place (comparateur optionnel)."},
        {"term": "Agrégation", "definition": "Réduction de plusieurs valeurs en une (somme, max, moyenne)."},
    ],
    explanation=(
        "Combine int.parse sur entrées texte, where pour filtrer, map pour transformer, sort pour ordonner. "
        "final eleves = [{'nom':'A','n':14},{'nom':'B','n':9}]; "
        "extraire admis puis trier par note décroissante est un pattern d'examen. "
        "Copie défensive : List.from ou spread [...source] avant sort si tu dois préserver l'original. "
        "Documente chaque étape ; évite tout dans un seul main illisible."
    ),
    code=(
        "void main() {\n"
        "  final raw = ['14', '8', '16', 'abc'];\n"
        "  final notes = raw\n"
        "      .map((s) => int.tryParse(s))\n"
        "      .whereType<int>()\n"
        "      .toList();\n"
        "  notes.sort((a, b) => b.compareTo(a));\n"
        "  final moyenne = notes.isEmpty\n"
        "      ? 0.0\n"
        "      : notes.reduce((a, b) => a + b) / notes.length;\n"
        "  print('Notes valides: $notes');\n"
        "  print('Moyenne: ${moyenne.toStringAsFixed(2)}');\n"
        "}\n"
    ),
    extra_code=(
        "void main() {\n"
        "  final classe = [\n"
        "    {'nom': 'Ada', 'note': 16},\n"
        "    {'nom': 'Bea', 'note': 11},\n"
        "    {'nom': 'Cal', 'note': 9},\n"
        "  ];\n"
        "  final admis = classe\n"
        "      .where((e) => (e['note'] as int) >= 10)\n"
        "      .map((e) => e['nom'] as String)\n"
        "      .toList();\n"
        "  print('Admis: $admis');\n"
        "}\n"
    ),
    lines=[
        (".map((s) => int.tryParse(s))", "Transforme String? en int?."),
        (".whereType<int>()", "Filtre les null et garde les int."),
        ("notes.sort((a, b) => b.compareTo(a))", "Tri décroissant sur place."),
        (".reduce((a, b) => a + b)", "Somme après filtrage (liste non vide ici)."),
    ],
    errors=[
        "reduce sur liste vide après filtrage.",
        "sort oublié quand l'énoncé demande un classement.",
        "Oublier tryParse / whereType sur données sales.",
        "Caster Map sans vérifier les types (as int sur null).",
    ],
    practices=[
        "Découpe en étapes nommées (parsed, valid, sorted).",
        "Gère le cas liste vide pour moyenne/somme.",
        "Préserve l'original si réutilisé ailleurs.",
        "Simule l'énoncé examen sur papier avant de coder.",
    ],
    question="Décris les étapes pour obtenir la moyenne des notes valides à partir d'une List<String>.",
    source="https://dart.dev/language/collections",
)

# Nombre de leçons dans ce pack (modules 1–5)
LESSON_COUNT = len(ENRICHED)