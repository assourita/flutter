"""
Contenu pédagogique enrichi — modules 11 à 15 (Flutter Learning Studio).
Sources officielles : docs.flutter.dev, dart.dev, api.flutter.dev.
Ton : préparation examen, objectif 14 décembre 2026.
"""

from __future__ import annotations

from typing import Any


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
) -> dict[str, Any]:
    entry: dict[str, Any] = {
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
    if definitions:
        entry["definitions"] = definitions
    return entry


ENRICHED: dict[str, dict] = {
    # ── Module 11 : Interactions et navigation ─────────────────────────────
    "Gestion des événements": _lesson(
        intro=(
            "Une application Flutter interactive réagit aux gestes et actions de l'utilisateur : "
            "appui, glisser, saisie clavier, etc. Ces signaux sont traités par des callbacks "
            "passés aux widgets. Comprendre ce mécanisme est indispensable pour l'examen : "
            "sans événement, un bouton ou un champ ne « fait » rien."
        ),
        analogy=(
            "Comme une sonnette à l'entrée d'une maison : le visiteur appuie (geste), "
            "le mécanisme déclenche un son (callback), et tu ouvres la porte (mise à jour de l'écran)."
        ),
        definition=(
            "Gestion des événements : association d'une action utilisateur (tap, changement de texte) "
            "à une fonction callback exécutée par Flutter lorsque l'événement se produit."
        ),
        definitions=[
            {"term": "Callback", "definition": "Fonction passée en paramètre, invoquée par le framework quand l'événement arrive."},
            {"term": "Gesture", "definition": "Reconnaissance de mouvements (tap, drag, long press) via GestureDetector ou widgets dérivés."},
            {"term": "Listener", "definition": "Widget bas niveau (ex. Listener, RawGestureDetector) pour les événements pointeur."},
        ],
        explanation=(
            "Sur docs.flutter.dev/ui/interactivity, Flutter distingue widgets « passifs » (affichage) "
            "et widgets qui acceptent des handlers : onPressed pour les boutons, onTap pour InkWell, "
            "onChanged pour TextField, onSubmitted, onLongPress, etc. Le callback est souvent une "
            "fonction anonyme () { ... } ou une référence de méthode. Si tu passes null (ex. onPressed: null), "
            "le widget est désactivé visuellement. Évite les traitements longs et synchrones dans un callback "
            "UI : délègue à une méthode async et affiche un indicateur de chargement. "
            "À l'oral, cite au moins deux types d'événements et le nom du paramètre correspondant."
        ),
        code=(
            "import 'package:flutter/material.dart';\n\n"
            "class TapDemo extends StatelessWidget {\n"
            "  const TapDemo({super.key});\n\n"
            "  @override\n"
            "  Widget build(BuildContext context) {\n"
            "    return InkWell(\n"
            "      onTap: () => ScaffoldMessenger.of(context).showSnackBar(\n"
            "        const SnackBar(content: Text('Événement tap reçu')),\n"
            "      ),\n"
            "      child: const Padding(\n"
            "        padding: EdgeInsets.all(16),\n"
            "        child: Text('Appuie ici'),\n"
            "      ),\n"
            "    );\n"
            "  }\n"
            "}\n"
        ),
        extra_code=(
            "GestureDetector(\n"
            "  onDoubleTap: () => debugPrint('double tap'),\n"
            "  onLongPress: () => debugPrint('appui long'),\n"
            "  child: const Icon(Icons.touch_app, size: 48),\n"
            ")\n"
        ),
        lines=[
            ("InkWell(", "Zone cliquable Material avec effet d'encre."),
            ("onTap: () => ...", "Callback exécuté à chaque tap."),
            ("ScaffoldMessenger.of(context)", "Accès au contexte pour afficher un SnackBar."),
            ("showSnackBar(...)", "Retour visuel immédiat après l'événement."),
        ],
        errors=[
            "Oublier le callback : le widget semble cliquable mais ne réagit pas.",
            "Effectuer un calcul lourd ou un await long directement dans onTap sans feedback.",
            "Utiliser un context invalide (widget déjà retiré de l'arbre).",
            "Confondre onTap (InkWell) et onPressed (boutons Material).",
        ],
        practices=[
            "Nommer les handlers (_onSavePressed) pour un code lisible à l'examen.",
            "Fournir un retour visuel (SnackBar, loader) après l'action.",
            "Désactiver les actions pendant un traitement async (onPressed: null).",
            "Tester sur émulateur : tap, double-tap, retour système.",
        ],
        question="Cite deux paramètres de callback pour des événements utilisateur en Flutter et leur rôle.",
        source="https://docs.flutter.dev/ui/interactivity",
    ),
    "onPressed": _lesson(
        intro=(
            "onPressed est le callback standard des boutons Material (ElevatedButton, TextButton, "
            "OutlinedButton, IconButton). C'est l'une des propriétés les plus demandées à l'examen "
            "car elle lie directement l'UI à une action métier (navigation, envoi de formulaire, etc.)."
        ),
        analogy=(
            "Le fil électrique entre l'interrupteur mural et la lampe : tant qu'il est branché "
            "(fonction non null), appuyer sur l'interrupteur allume la lampe."
        ),
        definition=(
            "onPressed : paramètre de type VoidCallback? ; fonction sans argument ni valeur de retour, "
            "appelée lorsque l'utilisateur active le bouton. null désactive le bouton."
        ),
        definitions=[
            {"term": "VoidCallback", "definition": "typedef void VoidCallback() — fonction sans paramètre."},
            {"term": "État désactivé", "definition": "onPressed: null grise le bouton et bloque les interactions."},
        ],
        explanation=(
            "D'après api.flutter.dev (ElevatedButton), onPressed reçoit typiquement une closure. "
            "Tu peux écrire onPressed: () { ... } ou onPressed: _handleSubmit si _handleSubmit est void. "
            "Pour désactiver pendant un chargement : stocke un bool _isLoading dans le State et passe "
            "onPressed: _isLoading ? null : _onSubmit. Après une navigation, assure-toi que le widget "
            "est encore monté (mounted) avant setState. Les boutons respectent aussi le thème Material "
            "pour l'état désactivé — pas besoin de gérer l'opacité à la main."
        ),
        code=(
            "ElevatedButton(\n"
            "  onPressed: () {\n"
            "    debugPrint('Inscription validée');\n"
            "  },\n"
            "  child: const Text('Valider'),\n"
            ")\n"
        ),
        extra_code=(
            "bool _busy = false;\n\n"
            "ElevatedButton(\n"
            "  onPressed: _busy ? null : () async {\n"
            "    setState(() => _busy = true);\n"
            "  },\n"
            "  child: _busy ? const CircularProgressIndicator() : const Text('Envoyer'),\n"
            ")\n"
        ),
        lines=[
            ("ElevatedButton(", "Bouton Material mis en avant."),
            ("onPressed: () { ... }", "Action au clic utilisateur."),
            ("child: const Text('Valider')", "Libellé du bouton."),
            ("onPressed: null", "Variante pour bouton désactivé."),
        ],
        errors=[
            "Passer une fonction async directement sans gérer les erreurs ni l'état loading.",
            "Appeler setState après dispose si l'async se termine trop tard.",
            "Oublier child alors que le bouton doit afficher un texte.",
            "Confondre onPressed avec onTap sur un widget non-bouton.",
        ],
        practices=[
            "Extraire la logique dans une méthode void _onPressed().",
            "Désactiver le bouton pendant les requêtes réseau.",
            "Utiliser const sur child quand le libellé est fixe.",
            "Vérifier mounted avant setState après await.",
        ],
        question="Comment désactiver programmatiquement un ElevatedButton ?",
        source="https://api.flutter.dev/flutter/material/ElevatedButton/onPressed.html",
    ),
    "Navigation entre écrans": _lesson(
        intro=(
            "La plupart des applications mobiles comportent plusieurs écrans. Flutter utilise un "
            "Navigator qui maintient une pile de routes : le sommet est l'écran visible. "
            "Navigation entre écrans signifie empiler ou retirer des routes selon le parcours utilisateur."
        ),
        analogy=(
            "Une pile d'assiettes sur une table : tu poses une assiette (nouvel écran) par-dessus pour "
            "manger un nouveau plat ; tu retires la dessus pour revenir au plat précédent."
        ),
        definition=(
            "Navigation par pile : chaque écran est une Route ; Navigator.push empile, Navigator.pop dépile. "
            "Le bouton retour Android/iOS appelle pop sur la route courante."
        ),
        definitions=[
            {"term": "Route", "definition": "Objet représentant un écran et sa transition (ex. MaterialPageRoute)."},
            {"term": "Navigator", "definition": "Widget gérant la pile de routes ; accessible via Navigator.of(context)."},
        ],
        explanation=(
            "La documentation docs.flutter.dev/ui/navigation présente le modèle impératif : "
            "Navigator.push(context, route) affiche une page, Navigator.pop(context) revient en arrière. "
            "Chaque route est construite par un builder qui reçoit un BuildContext. "
            "MaterialApp fournit un Navigator racine. Pour l'examen, dessine mentalement la pile : "
            "Home → Details → Edit. Trois push successifs, trois pop pour revenir à Home. "
            "Évite d'empiler des dizaines d'écrans identiques sans pop (fuites de mémoire et UX confuse)."
        ),
        code=(
            "// Dans le widget de l'écran d'accueil :\n"
            "onPressed: () {\n"
            "  Navigator.push(\n"
            "    context,\n"
            "    MaterialPageRoute(builder: (context) => const SettingsPage()),\n"
            "  );\n"
            "},\n"
        ),
        extra_code=(
            "FloatingActionButton(\n"
            "  onPressed: () => Navigator.pop(context),\n"
            "  child: const Icon(Icons.arrow_back),\n"
            ")\n"
        ),
        lines=[
            ("Navigator.push(", "Empile une nouvelle route."),
            ("context,", "Contexte pour trouver le Navigator ancestor."),
            ("MaterialPageRoute(", "Route avec transition Material."),
            ("builder: (context) => const SettingsPage()", "Construit le widget de la page."),
        ],
        errors=[
            "Navigator.push sans MaterialApp/Navigator ancestor (erreur runtime).",
            "Empiler la même page en boucle sans limite.",
            "pop jusqu'à vider la pile alors qu'il reste une route racine requise.",
            "Utiliser un context d'un widget déjà démonté.",
        ],
        practices=[
            "Schématiser la pile sur papier avant de coder un flux multi-écrans.",
            "Une page = un fichier widget dédié.",
            "Utiliser AppBar automatique avec leading retour sur les sous-écrans.",
            "Prévoir nom de routes pour les apps au-delà de 3–4 écrans.",
        ],
        question="Quelle structure de données le Navigator utilise-t-il pour gérer les écrans ?",
        source="https://docs.flutter.dev/ui/navigation",
    ),
    "Navigator.push": _lesson(
        intro=(
            "Navigator.push est la méthode fondamentale pour ouvrir un nouvel écran par-dessus l'actuel. "
            "Elle retourne un Future qui se complète lorsque la route poussée est retirée (pop), "
            "éventuellement avec une valeur de résultat — pattern essentiel pour les formulaires modaux."
        ),
        analogy=(
            "Ouvrir un nouveau dossier transparent posé sur ton bureau : tu continues à voir le bureau "
            "en dessous, mais tu travailles sur le dossier du dessus jusqu'à le refermer."
        ),
        definition=(
            "Future<T?> push<T>(BuildContext context, Route<T> route) : ajoute route au sommet de la pile "
            "et retourne un Future complété au pop avec une valeur optionnelle de type T."
        ),
        definitions=[
            {"term": "MaterialPageRoute", "definition": "Route plein écran avec animation slide Material Design."},
            {"term": "Résultat de navigation", "definition": "Valeur passée à pop, reçue via await push."},
        ],
        explanation=(
            "L'API Navigator (api.flutter.dev) générique T permet await Navigator.push<String>(...) "
            "puis if (result != null) { ... }. Le builder de MaterialPageRoute reçoit un context propre "
            "à la route. Utilise const sur le widget page si ses champs sont final et const. "
            "Ne recrée pas inutilement une route à chaque rebuild du parent — le push se fait dans un callback. "
            "Pour l'examen, écris de mémoire la signature : context + MaterialPageRoute(builder: ...)."
        ),
        code=(
            "final name = await Navigator.push<String>(\n"
            "  context,\n"
            "  MaterialPageRoute(\n"
            "    builder: (context) => const EditNamePage(),\n"
            "  ),\n"
            ");\n"
            "if (name != null) {\n"
            "  debugPrint('Nouveau nom: $name');\n"
            "}\n"
        ),
        extra_code=(
            "Navigator.push(\n"
            "  context,\n"
            "  MaterialPageRoute(builder: (context) => const AboutPage()),\n"
            ");\n"
        ),
        lines=[
            ("await Navigator.push<String>", "Attend le résultat typé String."),
            ("MaterialPageRoute(", "Définit la page et l'animation."),
            ("builder: (context) => const EditNamePage()", "Instancie l'écran poussé."),
            ("if (name != null)", "Traite le retour après pop."),
        ],
        errors=[
            "Oublier await alors qu'on a besoin du résultat du pop.",
            "Mauvais type générique T par rapport à Navigator.pop(context, value).",
            "push dans build() sans callback utilisateur (navigation en boucle).",
            "Page non const alors que tous les paramètres le permettent.",
        ],
        practices=[
            "Typer le Future (push<int>, push<bool>) pour la sécurité.",
            "Séparer la page poussée dans son propre fichier.",
            "Documenter quelle valeur pop renvoie.",
            "Tester le flux aller-retour sur émulateur.",
        ],
        question="Que renvoie Navigator.push et quand ce Future se complète-t-il ?",
        source="https://api.flutter.dev/flutter/widgets/Navigator/push.html",
    ),
    "Navigator.pop": _lesson(
        intro=(
            "Navigator.pop retire la route au sommet de la pile et révèle l'écran précédent. "
            "C'est l'équivalent du bouton « Retour ». Tu peux aussi renvoyer une donnée à l'écran "
            "qui avait appelé push — indispensable pour les écrans de sélection ou d'édition."
        ),
        analogy=(
            "Refermer le dossier du dessus et le retirer du bureau : le document en dessous redevient "
            "celui sur lequel tu travailles, éventuellement avec une note glissée entre les deux."
        ),
        definition=(
            "void pop<T>(BuildContext context, [T? result]) : dépile la route courante ; result est "
            "transmis au Future de l'appel push correspondant."
        ),
        definitions=[
            {"term": "Dépiler", "definition": "Retirer la route du sommet de la pile du Navigator."},
            {"term": "result", "definition": "Valeur optionnelle remontée à l'écran appelant."},
        ],
        explanation=(
            "Sur une page secondaire, AppBar(leading: BackButton) ou IconButton avec Navigator.pop(context) "
            "ferme l'écran. Pour renvoyer une valeur : Navigator.pop(context, 'Awa'). "
            "L'écran parent doit avoir await push. Si tu pop la dernière route racine, le comportement "
            "dépend de la plateforme (parfois fermeture de l'app). WillPopScope / PopScope (versions récentes) "
            "permettent d'intercepter le retour système. À l'examen, distingue pop() simple et pop avec résultat."
        ),
        code=(
            "ElevatedButton(\n"
            "  onPressed: () => Navigator.pop(context, controller.text.trim()),\n"
            "  child: const Text('Enregistrer et fermer'),\n"
            ")\n"
        ),
        extra_code=(
            "AppBar(\n"
            "  title: const Text('Détails'),\n"
            "  leading: IconButton(\n"
            "    icon: const Icon(Icons.close),\n"
            "    onPressed: () => Navigator.pop(context),\n"
            "  ),\n"
            ")\n"
        ),
        lines=[
            ("Navigator.pop(context)", "Ferme l'écran sans résultat."),
            ("Navigator.pop(context, controller.text.trim())", "Ferme et renvoie une String."),
            ("await Navigator.push", "Côté parent : récupère le résultat."),
            ("AppBar leading", "Bouton retour Material standard."),
        ],
        errors=[
            "pop sur la route racine sans route en dessous.",
            "Type de result incompatible avec le générique de push.",
            "Oublier de pop après validation alors que l'utilisateur attend un retour.",
            "pop avec un context qui ne correspond pas à la route active.",
        ],
        practices=[
            "Valider les données avant pop(result).",
            "Utiliser trim() sur les champs texte renvoyés.",
            "Garder cohérence entre bouton retour et geste système.",
            "Tester pop sans résultat et avec résultat.",
        ],
        question="Comment renvoyer une valeur booléenne à l'écran précédent après un pop ?",
        source="https://api.flutter.dev/flutter/widgets/Navigator/pop.html",
    ),
    "Routes": _lesson(
        intro=(
            "Une route encapsule un écran et la façon dont il apparaît ou disparaît. "
            "Au-delà de MaterialPageRoute ad hoc, Flutter permet des routes nommées déclarées "
            "dans MaterialApp pour centraliser les chemins de navigation."
        ),
        analogy=(
            "Les routes nommées ressemblent aux stations d'un métro : chaque nom ('/home', '/login') "
            "correspond à un quai (écran) sur le plan de la ville (application)."
        ),
        definition=(
            "Route : objet Route<T> associant un builder à une transition. Routes nommées : "
            "Map<String, WidgetBuilder> dans MaterialApp.routes, adressées par Navigator.pushNamed."
        ),
        definitions=[
            {"term": "initialRoute", "definition": "Route affichée au démarrage si home n'est pas utilisé seul."},
            {"term": "onGenerateRoute", "definition": "Callback pour créer des routes dynamiques ou avec arguments."},
        ],
        explanation=(
            "docs.flutter.dev/ui/navigation décrit routes: {'/': (_) => Home(), '/settings': (_) => Settings()}. "
            "Navigator.pushNamed(context, '/settings') évite d'instancier MaterialPageRoute partout. "
            "onGenerateRoute gère les routes inconnues ou parse les settings.arguments. "
            "Pour l'examen du 14 décembre, maîtrise au minimum : MaterialPageRoute + push, et la table routes. "
            "Navigator 2.0 / go_router est hors programme minimal mais « navigation structurée » l'introduit."
        ),
        code=(
            "MaterialApp(\n"
            "  initialRoute: '/',\n"
            "  routes: {\n"
            "    '/': (context) => const HomePage(),\n"
            "    '/profile': (context) => const ProfilePage(),\n"
            "  },\n"
            ")\n"
        ),
        extra_code=(
            "Navigator.pushNamed(context, '/profile');\n"
            "Navigator.popAndPushNamed(context, '/login');\n"
        ),
        lines=[
            ("routes: { ... }", "Table des routes nommées."),
            ("'/': (context) => const HomePage()", "Association chemin → widget."),
            ("pushNamed(context, '/profile')", "Navigation par chaîne."),
            ("initialRoute: '/'", "Point d'entrée de la pile."),
        ],
        errors=[
            "Route absente de la table → écran noir ou exception.",
            "Mélanger home et initialRoute sans comprendre la priorité.",
            "Nom de route sans slash initial incohérent avec les conventions.",
            "Dupliquer les mêmes builders dans routes et push manuels.",
        ],
        practices=[
            "Constantes pour les noms : static const routeName = '/profile';",
            "Un seul endroit pour la liste des routes.",
            "Documenter le mapping nom → écran.",
            "pushNamed pour flux simples ; onGenerateRoute si arguments.",
        ],
        question="Où déclare-t-on les routes nommées dans une app Material typique ?",
        source="https://docs.flutter.dev/ui/navigation#named-routes",
    ),
    "Passage de paramètres": _lesson(
        intro=(
            "Quand tu ouvres un écran de détail, tu dois souvent transmettre un identifiant, un titre "
            "ou un objet métier. Flutter offre plusieurs mécanismes : constructeur du widget, "
            "arguments de route, ou state management. L'examen favorise la solution typée et lisible."
        ),
        analogy=(
            "Joindre une étiquette au colis : l'étiquette (paramètre) indique au destinataire "
            "(écran Details) quel contenu ouvrir sans deviner."
        ),
        definition=(
            "Passage de paramètres : fournir des données immuables à un écran via champs final du widget "
            "(recommandé) ou via RouteSettings.arguments avec cast explicite."
        ),
        definitions=[
            {"term": "required", "definition": "Mot-clé de constructeur rendant un paramètre obligatoire."},
            {"term": "arguments", "definition": "Object? transporté par RouteSettings ; à caster avec prudence."},
        ],
        explanation=(
            "La méthode la plus sûre : class DetailPage extends StatelessWidget { final int courseId; "
            "const DetailPage({super.key, required this.courseId}); }. Puis Navigator.push(context, "
            "MaterialPageRoute(builder: (_) => DetailPage(courseId: 42))). "
            "Avec routes nommées : ModalRoute.of(context)!.settings.arguments as int. "
            "Évite de passer des objets mutables partagés sans copie. Pour l'examen, montre un exemple "
            "constructeur + push en cinq lignes."
        ),
        code=(
            "class CourseDetailPage extends StatelessWidget {\n"
            "  final int courseId;\n"
            "  const CourseDetailPage({super.key, required this.courseId});\n\n"
            "  @override\n"
            "  Widget build(BuildContext context) {\n"
            "    return Scaffold(\n"
            "      appBar: AppBar(title: Text('Cours #$courseId')),\n"
            "      body: Center(child: Text('Identifiant: $courseId')),\n"
            "    );\n"
            "  }\n"
            "}\n"
        ),
        extra_code=(
            "Navigator.push(\n"
            "  context,\n"
            "  MaterialPageRoute(\n"
            "    builder: (context) => const CourseDetailPage(courseId: 7),\n"
            "  ),\n"
            ");\n"
        ),
        lines=[
            ("final int courseId;", "Paramètre immuable de la page."),
            ("required this.courseId", "Obligation à la construction."),
            ("CourseDetailPage(courseId: 7)", "Valeur passée à l'ouverture."),
            ("Text('Cours #$courseId')", "Utilisation dans l'UI."),
        ],
        errors=[
            "Cast arguments sans vérifier le type (crash runtime).",
            "Passer un Map mutable modifié par plusieurs écrans.",
            "Oublier const sur le widget quand courseId est compile-time constant.",
            "Lire courseId depuis une variable globale au lieu du constructeur.",
        ],
        practices=[
            "Préférer constructeur typé à arguments anonymes.",
            "Champs final pour tous les paramètres d'écran.",
            "Valider les id > 0 avant navigation.",
            "Documenter les paramètres requis dans le constructeur.",
        ],
        question="Quelle approche type-safe recommandes-tu pour passer un id à une page de détail ?",
        source="https://docs.flutter.dev/ui/navigation#passing-arguments",
    ),
    "Navigation structurée": _lesson(
        intro=(
            "À mesure que l'application grandit, la navigation ad hoc (push partout) devient difficile "
            "à maintenir. Une navigation structurée définit un plan clair : noms de routes, flux "
            "onboarding → accueil → modules, et éventuellement packages comme go_router."
        ),
        analogy=(
            "Un plan de métro plutôt que des raccourcis à travers les jardins privés : chaque trajet "
            "utilisateur suit des lignes connues et documentées."
        ),
        definition=(
            "Navigation structurée : organisation centralisée des écrans, chemins et transitions, "
            "souvent via routes nommées, onGenerateRoute ou API déclarative (Navigator 2.0, go_router)."
        ),
        definitions=[
            {"term": "Deep linking", "definition": "Ouvrir un écran précis via une URL ou un lien système."},
            {"term": "Flux utilisateur", "definition": "Enchaînement attendu d'écrans (auth, tabs, détail)."},
        ],
        explanation=(
            "docs.flutter.dev recommande pour les petites apps MaterialPageRoute + discipline de nommage. "
            "Pour les apps moyennes : table routes + constantes + onGenerateRoute pour parser /item/:id. "
            "go_router (package communautaire) simplifie URL et état de navigation — cite-le à l'oral "
            "comme évolution, pas comme obligation à l'examen. Dessine un diagramme écrans/flèches avant "
            "de coder. Sépare navigation (qui va où) de la logique métier (services)."
        ),
        code=(
            "class AppRoutes {\n"
            "  static const home = '/';\n"
            "  static const exam = '/exam';\n"
            "}\n\n"
            "MaterialApp(\n"
            "  initialRoute: AppRoutes.home,\n"
            "  routes: {\n"
            "    AppRoutes.home: (_) => const HomePage(),\n"
            "    AppRoutes.exam: (_) => const ExamPage(),\n"
            "  },\n"
            ")\n"
        ),
        extra_code=(
            "// Package go_router (évolution courante) :\n"
            "// GoRouter(routes: [GoRoute(path: '/', builder: (_, __) => HomePage())])\n"
        ),
        lines=[
            ("class AppRoutes", "Centralise les chaînes de chemins."),
            ("static const home = '/'", "Évite les fautes de frappe."),
            ("initialRoute: AppRoutes.home", "Démarrage cohérent."),
            ("routes: { ... }", "Carte unique des écrans."),
        ],
        errors=[
            "Navigation « spaghetti » : push dispersés sans carte des écrans.",
            "Chemins en dur répétés ('/home' copié-collé partout).",
            "Mélanger plusieurs Navigator non documentés.",
            "Ignorer le retour arrière sur les flux d'inscription.",
        ],
        practices=[
            "Fichier routes.dart avec constantes et documentation.",
            "Schéma des écrans pour révision examen.",
            "Tests manuels de chaque chemin critique.",
            "Évoluer vers go_router seulement si le besoin URL/deep link apparaît.",
        ],
        question="Pourquoi centraliser les noms de routes dans une classe AppRoutes ?",
        source="https://docs.flutter.dev/ui/navigation",
    ),
    # ── Module 12 : Formulaires et gestion des états ───────────────────────
    "TextField": _lesson(
        intro=(
            "TextField est le widget Material de saisie de texte sur une ligne ou plusieurs lignes. "
            "Il apparaît dans presque tous les formulaires d'inscription, recherche ou commentaire. "
            "Tu dois savoir le configurer (decoration, clavier, masque) pour l'examen Flutter."
        ),
        analogy=(
            "Une case à remplir sur un formulaire papier : l'utilisateur écrit dedans, "
            "et toi tu lis ou réagis à chaque modification de l'encre."
        ),
        definition=(
            "TextField : widget contrôlé ou non contrôlé permettant la saisie textuelle, "
            "avec decoration Material (label, hint, border) et callbacks onChanged/onSubmitted."
        ),
        definitions=[
            {"term": "InputDecoration", "definition": "Style visuel du champ : labelText, hintText, errorText, border."},
            {"term": "keyboardType", "definition": "Type de clavier virtuel (email, number, multiline)."},
        ],
        explanation=(
            "api.flutter.dev/material/TextField expose controller pour lire/écrire le texte, "
            "obscureText pour les mots de passe, maxLines pour les zones multilignes. "
            "onChanged est appelé à chaque frappe — utile pour la validation en direct. "
            "onSubmitted se déclenche quand l'utilisateur valide au clavier (action « done »). "
            "Sans TextEditingController, le champ garde son état interne mais tu ne peux pas "
            "facilement préremplir ou réinitialiser. Pour l'examen, associe TextField à un controller "
            "dans un StatefulWidget."
        ),
        code=(
            "TextField(\n"
            "  decoration: const InputDecoration(\n"
            "    labelText: 'Email',\n"
            "    hintText: 'exemple@mail.com',\n"
            "    border: OutlineInputBorder(),\n"
            "  ),\n"
            "  keyboardType: TextInputType.emailAddress,\n"
            "  onChanged: (value) => debugPrint('Saisie: $value'),\n"
            ")\n"
        ),
        extra_code=(
            "TextField(\n"
            "  obscureText: true,\n"
            "  decoration: const InputDecoration(labelText: 'Mot de passe'),\n"
            ")\n"
        ),
        lines=[
            ("decoration: InputDecoration(...)", "Libellé, aide et bordure Material."),
            ("keyboardType: TextInputType.emailAddress", "Clavier adapté aux emails."),
            ("onChanged: (value) => ...", "Notification à chaque caractère."),
            ("obscureText: true", "Masque le texte (mot de passe)."),
        ],
        errors=[
            "Oublier InputDecoration : champ peu lisible à l'examen UI.",
            "Ne pas définir keyboardType pour les nombres ou emails.",
            "Lire le texte dans onChanged sans controller quand il faut le soumettre plus tard.",
            "TextField dans Column sans contrainte de hauteur si multiline mal configuré.",
        ],
        practices=[
            "Associer un TextEditingController pour soumission et reset.",
            "labelText clair pour l'accessibilité.",
            "obscureText + icône visibilité pour les mots de passe.",
            "Utiliser TextFormField dès qu'une validation Form est requise.",
        ],
        question="Quel paramètre affiche un clavier adapté aux adresses e-mail ?",
        source="https://api.flutter.dev/flutter/material/TextField-class.html",
    ),
    "TextEditingController": _lesson(
        intro=(
            "TextEditingController lie la valeur textuelle d'un TextField à ton code Dart. "
            "Tu peux lire controller.text, modifier le contenu, écouter les changements "
            "et libérer les ressources dans dispose — point souvent noté à l'examen."
        ),
        analogy=(
            "La télécommande du téléviseur : tu ne modifies pas l'image à la main sur l'écran, "
            "tu envoies des commandes via la télécommande (controller)."
        ),
        definition=(
            "TextEditingController extends ValueNotifier<TextEditingValue> ; "
            "stocke le texte, la sélection et le curseur d'un champ de saisie."
        ),
        definitions=[
            {"term": "text", "definition": "Propriété String actuelle du champ."},
            {"term": "dispose", "definition": "Libère les listeners ; obligatoire dans State.dispose."},
        ],
        explanation=(
            "Crée le controller dans initState : _emailController = TextEditingController(). "
            "Passe-le à TextField(controller: _emailController). "
            "À la soumission : final email = _emailController.text.trim(). "
            "Dans dispose : _emailController.dispose(); super.dispose(); — sinon fuite mémoire. "
            "Ne jamais recréer le controller dans build() : à chaque rebuild tu perdrais le focus et le texte. "
            "addListener permet de réagir aux changements hors onChanged."
        ),
        code=(
            "class _LoginState extends State<LoginPage> {\n"
            "  final _emailController = TextEditingController();\n\n"
            "  @override\n"
            "  void dispose() {\n"
            "    _emailController.dispose();\n"
            "    super.dispose();\n"
            "  }\n\n"
            "  @override\n"
            "  Widget build(BuildContext context) {\n"
            "    return TextField(\n"
            "      controller: _emailController,\n"
            "      decoration: const InputDecoration(labelText: 'Email'),\n"
            "    );\n"
            "  }\n"
            "}\n"
        ),
        extra_code=(
            "_emailController.text = 'demo@exemple.fr';\n"
            "_emailController.clear();\n"
        ),
        lines=[
            ("TextEditingController()", "Crée le contrôleur vide."),
            ("controller: _emailController", "Lie le champ au contrôleur."),
            ("_emailController.text", "Lit la valeur saisie."),
            ("dispose() { _emailController.dispose(); }", "Nettoyage obligatoire."),
        ],
        errors=[
            "Oublier dispose() sur le controller.",
            "Instancier le controller dans build().",
            "Oublier trim() avant validation ou envoi API.",
            "Partager un controller entre deux TextField en même temps.",
        ],
        practices=[
            "Un controller par TextField.",
            "initState pour création, dispose pour libération.",
            "Nommer _emailController, _passwordController.",
            "clear() après envoi réussi du formulaire.",
        ],
        question="Pourquoi faut-il appeler dispose() sur un TextEditingController ?",
        source="https://api.flutter.dev/flutter/widgets/TextEditingController-class.html",
    ),
    "Form": _lesson(
        intro=(
            "Form est un widget ancêtre qui regroupe plusieurs champs et coordonne leur validation. "
            "Il fournit FormState accessible via une GlobalKey pour valider ou réinitialiser "
            "tout le formulaire d'un coup — pattern standard du cookbook Flutter."
        ),
        analogy=(
            "Un dossier administratif : chaque feuille (TextFormField) est contrôlée, "
            "et le guichetier (FormState.validate) refuse le dossier si une feuille est incorrecte."
        ),
        definition=(
            "Form : widget avec State FormState ; validate() exécute tous les validator des descendants ; "
            "save() déclenche les onSaved des champs."
        ),
        definitions=[
            {"term": "GlobalKey<FormState>", "definition": "Clé globale permettant d'appeler validate() depuis un bouton."},
            {"term": "FormState", "definition": "État interne du Form ; bool validate(), void reset()."},
        ],
        explanation=(
            "docs.flutter.dev/cookbook/forms/validation : final _formKey = GlobalKey<FormState>(); "
            "puis Form(key: _formKey, child: Column(children: [...TextFormField...])). "
            "Au clic Valider : if (_formKey.currentState!.validate()) { submit(); }. "
            "validate retourne false dès qu'un validator renvoie une String d'erreur. "
            "AutovalidateMode.onUserInteraction valide après la première interaction. "
            "À l'examen, écris la séquence clé → Form → validate dans l'ordre."
        ),
        code=(
            "final _formKey = GlobalKey<FormState>();\n\n"
            "Form(\n"
            "  key: _formKey,\n"
            "  child: Column(\n"
            "    children: [\n"
            "      TextFormField(\n"
            "        validator: (v) =>\n"
            "            (v == null || v.isEmpty) ? 'Champ requis' : null,\n"
            "      ),\n"
            "      ElevatedButton(\n"
            "        onPressed: () {\n"
            "          if (_formKey.currentState!.validate()) {\n"
            "            debugPrint('Formulaire valide');\n"
            "          }\n"
            "        },\n"
            "        child: const Text('Valider'),\n"
            "      ),\n"
            "    ],\n"
            "  ),\n"
            ")\n"
        ),
        extra_code=(
            "_formKey.currentState?.reset();\n"
            "// Remet les champs à leur valeur initiale\n"
        ),
        lines=[
            ("GlobalKey<FormState>()", "Référence stable au FormState."),
            ("Form(key: _formKey, ...)", "Attache la clé au Form."),
            ("currentState!.validate()", "Lance tous les validateurs."),
            ("if (... validate())", "N'envoie que si tout est OK."),
        ],
        errors=[
            "Oublier la GlobalKey : impossible de valider depuis le bouton.",
            "TextField au lieu de TextFormField dans un Form (pas de validator intégré).",
            "validate() sans tester la valeur de retour bool.",
            "Recréer la GlobalKey à chaque build.",
        ],
        practices=[
            "Une Form par écran de saisie complexe.",
            "Messages d'erreur en français clair.",
            "Désactiver le bouton submit pendant l'envoi réseau.",
            "reset() après succès si l'écran reste ouvert.",
        ],
        question="Comment déclencher la validation de tous les champs d'un Form ?",
        source="https://docs.flutter.dev/cookbook/forms/validation",
    ),
    "TextFormField": _lesson(
        intro=(
            "TextFormField combine TextField et intégration Form : validator, onSaved, initialValue. "
            "C'est le widget à utiliser dans un Form pour l'examen, pas un TextField nu."
        ),
        analogy=(
            "Une case du dossier administrative avec un tampon « contrôle qualité » (validator) "
            "qui doit être vide pour valider le dossier."
        ),
        definition=(
            "TextFormField : sous-classe de FormField<String> ; validator retourne null si OK, "
            "sinon un message d'erreur affiché sous le champ."
        ),
        definitions=[
            {"term": "validator", "definition": "String? Function(String?)? ; null = valide."},
            {"term": "onSaved", "definition": "Callback appelé quand save() est invoqué sur le Form."},
        ],
        explanation=(
            "Le validator reçoit la valeur actuelle (nullable). Pattern courant : "
            "(v) => v == null || v.isEmpty ? 'Requis' : null. "
            "Pour email : RegExp ou validation simple contient @. "
            "decoration peut inclure errorText mais validator remplit error automatiquement. "
            "TextFormField peut prendre controller OU initialValue, pas les deux. "
            "Entraîne-toi à écrire un validator de longueur minimale pour mot de passe."
        ),
        code=(
            "TextFormField(\n"
            "  decoration: const InputDecoration(labelText: 'Nom'),\n"
            "  validator: (value) {\n"
            "    if (value == null || value.trim().isEmpty) {\n"
            "      return 'Le nom est obligatoire';\n"
            "    }\n"
            "    if (value.trim().length < 2) {\n"
            "      return 'Au moins 2 caractères';\n"
            "    }\n"
            "    return null;\n"
            "  },\n"
            ")\n"
        ),
        extra_code=(
            "TextFormField(\n"
            "  keyboardType: TextInputType.number,\n"
            "  validator: (v) => int.tryParse(v ?? '') == null ? 'Nombre invalide' : null,\n"
            ")\n"
        ),
        lines=[
            ("validator: (value) { ... }", "Logique de validation par champ."),
            ("return null;", "Indique que la valeur est acceptée."),
            ("return '...';", "Message d'erreur affiché à l'utilisateur."),
            ("value.trim()", "Ignore espaces inutiles."),
        ],
        errors=[
            "validator qui retourne toujours null (validation inutile).",
            "Oublier trim() sur les champs texte.",
            "Utiliser TextField dans Form sans migrer vers TextFormField.",
            "Controller et initialValue en même temps.",
        ],
        practices=[
            "Messages d'erreur précis et actionnables.",
            "Validators courts, logique métier dans des fonctions.",
            "Tester chaque règle (vide, trop court, format).",
            "autovalidateMode après première soumission ratée.",
        ],
        question="Que doit renvoyer validator lorsque le champ est correct ?",
        source="https://api.flutter.dev/flutter/material/TextFormField-class.html",
    ),
    "Validation": _lesson(
        intro=(
            "La validation vérifie que les données saisies respectent les règles métier avant "
            "envoi au serveur ou changement d'état. En Flutter, elle se fait côté UI avec Form "
            "et validators, complétée par des contrôles serveur en production."
        ),
        analogy=(
            "Contrôle à l'entrée de l'examen : on vérifie ta convocation avant de te laisser entrer "
            "en salle — pas seulement quand tu rends la copie."
        ),
        definition=(
            "Validation : ensemble de règles (obligatoire, format, longueur) évaluées sur les champs ; "
            "échec = message utilisateur et blocage de la soumission."
        ),
        definitions=[
            {"term": "Validation synchrone", "definition": "Règles immédiates dans validator (vide, regex)."},
            {"term": "Validation asynchrone", "definition": "Ex. vérifier un pseudo disponible via API (hors base examen)."},
        ],
        explanation=(
            "Workflow : utilisateur remplit → appuie Valider → formKey.currentState!.validate() → "
            "si true, lire les controllers et appeler l'API. "
            "Ne jamais faire confiance uniquement à la validation client en production. "
            "Affiche les erreurs près du champ (TextFormField) et globales en SnackBar si besoin. "
            "Pour l'examen du 14 décembre, maîtrise validate + au moins deux règles sur un champ. "
            "Distingue validation (format) et sanitization (trim, toLowerCase)."
        ),
        code=(
            "void _submit() {\n"
            "  if (!(_formKey.currentState?.validate() ?? false)) return;\n"
            "  final name = _nameController.text.trim();\n"
            "  debugPrint('Envoi: $name');\n"
            "}\n"
        ),
        extra_code=(
            "String? _validateEmail(String? value) {\n"
            "  if (value == null || !value.contains('@')) return 'Email invalide';\n"
            "  return null;\n"
            "}\n"
        ),
        lines=[
            ("currentState?.validate()", "Demande validation globale."),
            ("?? false", "Sécurité si currentState null."),
            ("return; si false", "Stoppe la soumission."),
            ("trim() avant envoi", "Nettoie la saisie."),
        ],
        errors=[
            "Soumettre sans appeler validate().",
            "Messages d'erreur vagues (« Erreur »).",
            "Valider uniquement côté serveur sans feedback UI.",
            "Ignorer les espaces en début/fin de chaîne.",
        ],
        practices=[
            "validate() puis trim() puis envoi.",
            "Règles réutilisables dans des fonctions String? Function(String?).",
            "Tester cas limites : vide, 1 caractère, caractères spéciaux.",
            "Feedback visuel sur le bouton après échec.",
        ],
        question="Pourquoi valider le formulaire avant d'appeler une API ?",
        source="https://docs.flutter.dev/cookbook/forms/validation",
    ),
    "StatefulWidget": _lesson(
        intro=(
            "StatefulWidget représente une partie d'UI dont l'apparence dépend d'un état mutable "
            "conservé entre les reconstructions. Compteur, formulaire, chargement async : "
            "autant de cas d'examen classiques."
        ),
        analogy=(
            "Un tableau d'affichage électronique dans une gare : le cadre reste, "
            "mais les horaires (état) changent sans remplacer tout le bâtiment."
        ),
        definition=(
            "StatefulWidget : widget immutable dont createState() produit un objet State "
            "persistant contenant les variables mutables et build()."
        ),
        definitions=[
            {"term": "State<T>", "definition": "Objet mutable lié au widget ; héberge build et setState."},
            {"term": "createState", "definition": "Méthode retournant une instance State (souvent privée _)."},
        ],
        explanation=(
            "docs.flutter.dev/ui/interactivity : class MyWidget extends StatefulWidget { ... "
            "State<MyWidget> createState() => _MyWidgetState(); }. "
            "Le State survit aux rebuilds tant que le widget reste monté. "
            "Place l'état le plus bas possible dans l'arbre pour limiter les rebuilds. "
            "Ne mets pas de variables mutables dans StatelessWidget. "
            "À l'oral : explique pourquoi createState existe (séparation config immutable / état mutable)."
        ),
        code=(
            "class CounterPage extends StatefulWidget {\n"
            "  const CounterPage({super.key});\n"
            "  @override\n"
            "  State<CounterPage> createState() => _CounterPageState();\n"
            "}\n\n"
            "class _CounterPageState extends State<CounterPage> {\n"
            "  int _count = 0;\n\n"
            "  @override\n"
            "  Widget build(BuildContext context) {\n"
            "    return Text('Compteur: $_count');\n"
            "  }\n"
            "}\n"
        ),
        extra_code=(
            "FloatingActionButton(\n"
            "  onPressed: () => setState(() => _count++),\n"
            "  child: const Icon(Icons.add),\n"
            ")\n"
        ),
        lines=[
            ("extends StatefulWidget", "Déclare un widget à état."),
            ("createState() => _CounterPageState()", "Fabrique l'objet State."),
            ("class _CounterPageState extends State<CounterPage>", "État privé lié au widget."),
            ("int _count = 0;", "Variable mutable dans le State."),
        ],
        errors=[
            "Modifier _count dans build sans setState.",
            "État global partout au lieu de State local.",
            "Oublier super.initState() / super.dispose().",
            "StatefulWidget alors que Stateless suffit (pas de changement local).",
        ],
        practices=[
            "Préférer Stateless si les données viennent uniquement du parent.",
            "Préfixe _ sur les champs d'état privés.",
            "initState pour controllers, dispose pour nettoyage.",
            "Extraire sous-widgets Stateless pour les parties statiques.",
        ],
        question="Quelle méthode de StatefulWidget crée l'objet State ?",
        source="https://docs.flutter.dev/ui/interactivity",
    ),
    "StatelessWidget": _lesson(
        intro=(
            "StatelessWidget décrit une UI qui ne dépend que des paramètres (final) passés au "
            "constructeur et du contexte hérité (Theme, MediaQuery). C'est le type par défaut "
            "à privilégier quand aucun état local n'est nécessaire."
        ),
        analogy=(
            "Une affiche imprimée : le contenu est fixé tant que tu n'en imprimes pas une nouvelle "
            "avec d'autres paramètres."
        ),
        definition=(
            "StatelessWidget : sous-classe de Widget avec une seule méthode build ; "
            "aucun état mutable interne — changement = nouveau widget avec nouvelles props."
        ),
        definitions=[
            {"term": "build(BuildContext context)", "definition": "Construit l'arbre de widgets descendants."},
            {"term": "const constructor", "definition": "Permet à Flutter de réutiliser l'instance si les champs sont const."},
        ],
        explanation=(
            "Text, Icon, Padding sont souvent stateless. Le parent recharge build avec de nouvelles "
            "valeurs si les données changent (Provider, setState ailleurs). "
            "build peut être appelé souvent : évite calculs lourds sans cache. "
            "Utilise const sur le constructeur et les enfants quand possible pour la performance. "
            "À l'examen : compare Stateless (immutable) vs Stateful (état local)."
        ),
        code=(
            "class Greeting extends StatelessWidget {\n"
            "  final String name;\n"
            "  const Greeting({super.key, required this.name});\n\n"
            "  @override\n"
            "  Widget build(BuildContext context) {\n"
            "    return Text('Bonjour, $name');\n"
            "  }\n"
            "}\n"
        ),
        extra_code=(
            "const Greeting(name: 'Awa');\n"
            "// Réutilisation optimisée grâce à const\n"
        ),
        lines=[
            ("final String name;", "Paramètre immuable."),
            ("const Greeting(...)", "Constructeur const."),
            ("Widget build(BuildContext context)", "Point de composition UI."),
            ("return Text('Bonjour, $name');", "Affichage dérivé des props."),
        ],
        errors=[
            "Stocker un compteur mutable dans un StatelessWidget.",
            "Oublier required sur les paramètres obligatoires.",
            "Créer TextEditingController dans build d'un Stateless.",
            "Ignorer const quand tous les arguments sont constants.",
        ],
        practices=[
            "Choisir Stateless par défaut.",
            "Champs final pour toutes les propriétés.",
            "Découper l'UI en petits Stateless réutilisables.",
            "const là où le linter le suggère.",
        ],
        question="Quand préférer StatelessWidget plutôt que StatefulWidget ?",
        source="https://docs.flutter.dev/ui/interactivity",
    ),
    "setState()": _lesson(
        intro=(
            "setState informe Flutter que l'état interne du State a changé et qu'il faut "
            "rappeler build pour mettre à jour l'écran. Sans cet appel, la variable change "
            "en mémoire mais l'utilisateur ne voit rien — piège classique à l'examen."
        ),
        analogy=(
            "Tu modifies le score au tableau, puis tu sonnes pour que toute la classe "
            "regarde à nouveau le tableau."
        ),
        definition=(
            "void setState(VoidCallback fn) : exécute fn puis marque le State comme dirty "
            "et planifie une reconstruction de build."
        ),
        definitions=[
            {"term": "mounted", "definition": "Booléen true tant que le State est dans l'arbre."},
            {"term": "Rebuild", "definition": "Nouvel appel de build pour refléter le nouvel état."},
        ],
        explanation=(
            "Pattern : setState(() { _count++; }); — les mutations d'état UI vont dans la closure. "
            "Ne pas appeler setState après dispose : vérifier if (!mounted) return après un await. "
            "setState ne reconstruit que le subtree de ce State, pas toute l'app. "
            "Évite setState vide ou avec logique async longue à l'intérieur ; fais l'async dehors puis "
            "setState court pour assigner le résultat. api.flutter.dev/widgets/State/setState documente le contrat."
        ),
        code=(
            "ElevatedButton(\n"
            "  onPressed: () {\n"
            "    setState(() {\n"
            "      _count++;\n"
            "    });\n"
            "  },\n"
            "  child: Text('Valeur: $_count'),\n"
            ")\n"
        ),
        extra_code=(
            "Future<void> _load() async {\n"
            "  final data = await fetchData();\n"
            "  if (!mounted) return;\n"
            "  setState(() => _data = data);\n"
            "}\n"
        ),
        lines=[
            ("setState(() {", "Ouvre la mutation contrôlée."),
            ("_count++;", "Modifie l'état local."),
            ("});", "Déclenche le rebuild."),
            ("if (!mounted) return;", "Sécurité après async."),
        ],
        errors=[
            "Incrémenter _count sans setState.",
            "setState après dispose (crash ou warning).",
            "Appeler setState depuis initState sans besoin (préférer assignation directe).",
            "Mettre tout un fetch réseau dans setState.",
        ],
        practices=[
            "Mutations UI minimales dans la closure.",
            "Vérifier mounted après await.",
            "Séparer logique async et setState final.",
            "Ne pas abuser : extrait vers state management si l'arbre grossit.",
        ],
        question="Que voit l'utilisateur si tu modifies _count sans setState ?",
        source="https://api.flutter.dev/flutter/widgets/State/setState.html",
    ),
    "Cycle de vie des widgets": _lesson(
        intro=(
            "Les StatefulWidget traversent des phases : création du State, initState, didChangeDependencies, "
            "build répétés, setState, dispose. Comprendre ce cycle évite les fuites et les bugs "
            "après navigation — fréquemment évalué à l'oral Flutter."
        ),
        analogy=(
            "Vie d'un plant en pot : plantation (initState), arrosage régulier (build/setState), "
            "rempotage si besoin (didUpdateWidget), compost en fin de vie (dispose)."
        ),
        definition=(
            "Cycle de vie : enchaînement createState → initState → build* → dispose ; "
            "méthodes de State pour initialiser ressources et les libérer."
        ),
        definitions=[
            {"term": "initState", "definition": "Premier hook ; appelé une fois ; pas de context.dependOnInheritedWidgetOfExactType abusif ici."},
            {"term": "dispose", "definition": "Dernier hook ; libère controllers, streams, timers."},
            {"term": "didUpdateWidget", "definition": "Widget parent a changé avec nouveau widget configuré."},
        ],
        explanation=(
            "initState : super.initState(); puis création TextEditingController, abonnements. "
            "build : décrit l'UI, peut être appelé très souvent — pas d'effets de bord lourds. "
            "dispose : controller.dispose(); super.dispose(); "
            "Après Navigator.pop, dispose est appelé sur la page fermée. "
            "setState après dispose lève une erreur. "
            "Pour révision 14 déc : cite initState et dispose avec un exemple controller."
        ),
        code=(
            "class _FormState extends State<EmailForm> {\n"
            "  late final TextEditingController _controller;\n\n"
            "  @override\n"
            "  void initState() {\n"
            "    super.initState();\n"
            "    _controller = TextEditingController();\n"
            "  }\n\n"
            "  @override\n"
            "  void dispose() {\n"
            "    _controller.dispose();\n"
            "    super.dispose();\n"
            "  }\n\n"
            "  @override\n"
            "  Widget build(BuildContext context) {\n"
            "    return TextField(controller: _controller);\n"
            "  }\n"
            "}\n"
        ),
        extra_code=(
            "@override\n"
            "void didChangeDependencies() {\n"
            "  super.didChangeDependencies();\n"
            "  // Theme, Localizations disponibles\n"
            "}\n"
        ),
        lines=[
            ("initState() { super.initState(); ... }", "Initialisation unique."),
            ("late final TextEditingController", "Champ initialisé dans initState."),
            ("build(...) { return ... }", "Peut être rappelé souvent."),
            ("dispose() { _controller.dispose(); super.dispose(); }", "Nettoyage final."),
        ],
        errors=[
            "Créer le controller dans build au lieu de initState.",
            "Oublier super.initState() ou super.dispose().",
            "setState après que la page a été pop.",
            "Laisser un StreamSubscription ouverte sans cancel dans dispose.",
        ],
        practices=[
            "Symétrie : tout ce qui est créé dans initState est libéré dans dispose.",
            "mounted après tout Future.",
            "Éviter logique métier lourde dans build.",
            "Tracer mentalement le cycle lors d'une navigation push/pop.",
        ],
        question="Où doit-on libérer un TextEditingController dans un StatefulWidget ?",
        source="https://api.flutter.dev/flutter/widgets/State-class.html",
    ),
    # ── Module 13 : Données et communication ───────────────────────────────
    "JSON": _lesson(
        intro=(
            "JSON (JavaScript Object Notation) est le format texte le plus utilisé pour échanger "
            "des données entre une application Flutter et un serveur. En Dart, la bibliothèque "
            "dart:convert fournit jsonEncode et jsonDecode."
        ),
        analogy=(
            "Une valise standardisée : peu importe le pays, tout le monde reconnaît le format "
            "pour ouvrir et lire les objets à l'intérieur."
        ),
        definition=(
            "JSON : notation de paires clé/valeur et tableaux ; en Dart décodé en Map<String, dynamic> "
            "ou List<dynamic> selon la racine du document."
        ),
        definitions=[
            {"term": "jsonDecode", "definition": "Convertit une String JSON en objet Dart (Map/List)."},
            {"term": "jsonEncode", "definition": "Sérialise un Map/List compatible en String JSON."},
        ],
        explanation=(
            "dart.dev/guides/json : import 'dart:convert'; final map = jsonDecode('{\"title\":\"Dart\"}') "
            "as Map<String, dynamic>; print(map['title']). "
            "Les clés JSON deviennent des String ; les nombres peuvent être int ou double. "
            "Cast explicite as Map<String, dynamic> évite les ambiguïtés. "
            "Toujours valider la structure avant d'accéder aux clés — une API peut renvoyer null ou un type inattendu. "
            "Pour l'examen, écris un jsonDecode minimal et explique le type résultat."
        ),
        code=(
            "import 'dart:convert';\n\n"
            "void main() {\n"
            "  const raw = '{\"id\": 1, \"title\": \"Flutter\"}';\n"
            "  final map = jsonDecode(raw) as Map<String, dynamic>;\n"
            "  print(map['title']); // Flutter\n"
            "}\n"
        ),
        extra_code=(
            "final encoded = jsonEncode({'id': 1, 'title': 'Flutter'});\n"
            "print(encoded);\n"
        ),
        lines=[
            ("import 'dart:convert';", "Bibliothèque standard JSON."),
            ("jsonDecode(raw)", "Parse la chaîne JSON."),
            ("as Map<String, dynamic>", "Cast pour accès typé aux clés."),
            ("map['title']", "Lecture d'une propriété."),
        ],
        errors=[
            "jsonDecode sans cast puis accès direct non sécurisé.",
            "Supposer qu'une clé existe toujours (null).",
            "Confondre String JSON et Map déjà décodée.",
            "Oublier les guillemets échappés dans les chaînes JSON littérales.",
        ],
        practices=[
            "Modèles Dart avec fromJson/toJson pour encapsuler le parsing.",
            "Vérifier les types après decode (is Map, is List).",
            "Gérer les réponses API avec status + body JSON.",
            "Tester avec un JSON minimal à la main avant l'API réelle.",
        ],
        question="Quelle fonction Dart transforme une chaîne JSON en Map ?",
        source="https://dart.dev/guides/json",
    ),
    "Sérialisation": _lesson(
        intro=(
            "Sérialiser, c'est transformer un objet métier Dart en structure transmissible "
            "(souvent Map puis JSON) pour l'envoyer à une API ou le stocker. "
            "C'est l'étape « aller » du pont objet ↔ réseau."
        ),
        analogy=(
            "Plier une tente proprement pour la mettre dans un sac de voyage : "
            "l'objet volumineux devient un format compact standard."
        ),
        definition=(
            "Sérialisation : conversion objet Dart → représentation linéaire (Map, String JSON) "
            "via des méthodes toJson ou jsonEncode."
        ),
        definitions=[
            {"term": "toJson", "definition": "Méthode instance retournant Map<String, dynamic>."},
            {"term": "Encodage", "definition": "jsonEncode appliqué au Map produit par toJson."},
        ],
        explanation=(
            "Pattern officiel : class Course { final int id; final String title; "
            "Map<String, dynamic> toJson() => {'id': id, 'title': title}; }. "
            "Pour envoyer : http.post(..., body: jsonEncode(course.toJson())). "
            "N'inclus que des types JSON-compatibles (String, num, bool, null, List, Map). "
            "DateTime doit être converti en String ISO. "
            "Tests unitaires sur toJson garantissent que les clés correspondent au contrat API."
        ),
        code=(
            "class Course {\n"
            "  final int id;\n"
            "  final String title;\n"
            "  const Course({required this.id, required this.title});\n\n"
            "  Map<String, dynamic> toJson() => {\n"
            "        'id': id,\n"
            "        'title': title,\n"
            "      };\n"
            "}\n"
        ),
        extra_code=(
            "import 'dart:convert';\n"
            "final body = jsonEncode(Course(id: 3, title: 'Dart').toJson());\n"
        ),
        lines=[
            ("Map<String, dynamic> toJson()", "Contrat de sérialisation."),
            ("'id': id", "Clé API alignée sur le champ."),
            ("jsonEncode(...)", "Produit le corps HTTP JSON."),
            ("const Course(...)", "Objet métier avant envoi."),
        ],
        errors=[
            "Oublier un champ obligatoire côté serveur dans toJson.",
            "Encoder un objet DateTime brut sans toIso8601String().",
            "Clés JSON différentes entre envoi et doc API.",
            "Boucles d'objets sans toJson récursif.",
        ],
        practices=[
            "Symétrie stricte fromJson / toJson.",
            "Nommer les clés comme l'API REST.",
            "Tests sur un exemple fixe.",
            "Séparer modèle métier et DTO si l'API évolue.",
        ],
        question="Que doit retourner une méthode toJson typique ?",
        source="https://dart.dev/guides/json",
    ),
    "Désérialisation": _lesson(
        intro=(
            "Désérialiser reconstruit des objets Dart à partir de JSON reçu (réponse HTTP, fichier). "
            "C'est l'étape « retour » indispensable pour afficher des listes de cours, utilisateurs, etc."
        ),
        analogy=(
            "Déplier la tente à l'arrivée au camping : tu retrouves la forme utilisable "
            "à partir du sac compact."
        ),
        definition=(
            "Désérialisation : JSON (Map) → instances Dart via factory fromJson ou constructeurs "
            "avec casts et validation null-safe."
        ),
        definitions=[
            {"term": "factory fromJson", "definition": "Constructeur nommé construisant l'objet depuis Map."},
            {"term": "Cast as", "definition": "Conversion explicite de dynamic vers String, int, etc."},
        ],
        explanation=(
            "factory Course.fromJson(Map<String, dynamic> json) => Course("
            "id: json['id'] as int, title: json['title'] as String); "
            "Pour listes : (jsonDecode(body) as List).map((e) => Course.fromJson(e as Map<String, dynamic>)). "
            "Utilise json['id'] as int? avec gestion null si l'API est incertaine. "
            "int.tryParse pour les nombres en String. "
            "À l'examen, écris fromJson sur 4 lignes sans oublier le cast."
        ),
        code=(
            "factory Course.fromJson(Map<String, dynamic> json) {\n"
            "  return Course(\n"
            "    id: json['id'] as int,\n"
            "    title: json['title'] as String,\n"
            "  );\n"
            "}\n"
        ),
        extra_code=(
            "final list = (jsonDecode(body) as List<dynamic>)\n"
            "    .map((e) => Course.fromJson(e as Map<String, dynamic>))\n"
            "    .toList();\n"
        ),
        lines=[
            ("factory Course.fromJson", "Point d'entrée depuis JSON."),
            ("json['id'] as int", "Cast explicite depuis dynamic."),
            ("return Course(...)", "Construit l'instance typée."),
            (".map((e) => Course.fromJson(...))", "Liste d'objets depuis JSON array."),
        ],
        errors=[
            "Cast trop optimiste (crash si type différent).",
            "Oublier que jsonDecode d'un tableau renvoie List, pas Map.",
            "Ne pas gérer les champs nullable de l'API.",
            "fromJson sans vérifier json['key'] != null.",
        ],
        practices=[
            "Casts explicites pour l'examen écrit.",
            "try/catch ou modèle partiel si API instable.",
            "Tests avec JSON fixture en string.",
            "Documenter les champs requis vs optionnels.",
        ],
        question="Pourquoi utiliser un factory fromJson plutôt qu'un constructeur générique ?",
        source="https://dart.dev/guides/json",
    ),
    "Requêtes HTTP": _lesson(
        intro=(
            "Les requêtes HTTP permettent à Flutter de communiquer avec des serveurs distants. "
            "Le package http (ou dio) fournit get, post, etc. Toujours en async/await avec "
            "vérification du statusCode."
        ),
        analogy=(
            "Envoyer une lettre recommandée : tu postes (requête), attends la réponse, "
            "puis lis le contenu ou gères le refus."
        ),
        definition=(
            "Requête HTTP : échange client-serveur (méthode, URL, en-têtes, corps) ; "
            "en Dart via http.get(Uri.parse(url)) retournant Future<Response>."
        ),
        definitions=[
            {"term": "Uri.parse", "definition": "Construit une URI valide à partir d'une chaîne."},
            {"term": "statusCode", "definition": "Code entier HTTP (200 OK, 404 introuvable, 500 erreur serveur)."},
        ],
        explanation=(
            "docs.flutter.dev/cookbook/networking/fetch-data : "
            "final response = await http.get(Uri.parse('https://api.example.com/courses')); "
            "if (response.statusCode == 200) { final data = jsonDecode(response.body); ... } "
            "else { throw Exception('Échec'); }. "
            "N'oublie pas les permissions réseau (Android manifest, iOS ATS). "
            "Ne bloque jamais l'UI thread : await dans un callback ou initState, pas de sleep sync. "
            "Pour l'examen : enchaînement get → statusCode → jsonDecode."
        ),
        code=(
            "import 'dart:convert';\n"
            "import 'package:http/http.dart' as http;\n\n"
            "Future<List<Course>> fetchCourses() async {\n"
            "  final res = await http.get(Uri.parse('https://example.com/api/courses'));\n"
            "  if (res.statusCode != 200) {\n"
            "    throw Exception('HTTP ${res.statusCode}');\n"
            "  }\n"
            "  final list = jsonDecode(res.body) as List<dynamic>;\n"
            "  return list\n"
            "      .map((e) => Course.fromJson(e as Map<String, dynamic>))\n"
            "      .toList();\n"
            "}\n"
        ),
        extra_code=(
            "final res = await http.post(\n"
            "  Uri.parse('https://example.com/api/login'),\n"
            "  headers: {'Content-Type': 'application/json'},\n"
            "  body: jsonEncode({'email': email, 'password': password}),\n"
            ");\n"
        ),
        lines=[
            ("await http.get(Uri.parse(...))", "Requête GET asynchrone."),
            ("res.statusCode != 200", "Contrôle de succès HTTP."),
            ("jsonDecode(res.body)", "Corps de réponse en JSON."),
            (".map((e) => Course.fromJson(...))", "Conversion en objets."),
        ],
        errors=[
            "Ignorer statusCode et parser une page d'erreur HTML.",
            "Bloquer l'UI sans indicateur de chargement.",
            "URL incorrecte ou http au lieu de https en production.",
            "Oublier import package:http et dépendance pubspec.",
        ],
        practices=[
            "Fonction fetch dans un service, pas dans build.",
            "Timeouts et try/catch.",
            "Logs debugPrint en dev seulement.",
            "Tester avec une API publique de démo.",
        ],
        question="Pourquoi les appels http.get sont-ils précédés de await ?",
        source="https://docs.flutter.dev/cookbook/networking/fetch-data",
    ),
    "API REST": _lesson(
        intro=(
            "Une API REST expose des ressources (utilisateurs, cours) via des URLs et des verbes HTTP. "
            "Flutter consomme ces endpoints en JSON. Comprendre GET/POST est attendu pour "
            "relier l'UI au backend à l'examen."
        ),
        analogy=(
            "Un guichet de bibliothèque : GET = consulter un livre, POST = déposer une nouvelle fiche, "
            "DELETE = retirer un ouvrage du catalogue."
        ),
        definition=(
            "API REST : style architectural utilisant HTTP sans état ; ressources identifiées par URL ; "
            "représentations souvent JSON."
        ),
        definitions=[
            {"term": "Endpoint", "definition": "URL précise d'une ressource, ex. /api/v1/courses."},
            {"term": "Corps (body)", "definition": "Payload JSON envoyé avec POST ou PUT."},
        ],
        explanation=(
            "Convention courante : GET /courses liste ou détail, POST /courses crée, PUT/PATCH met à jour, "
            "DELETE supprime. En-têtes Authorization: Bearer <token> pour l'auth. "
            "Sépare ApiClient (HTTP brut) et Repository (logique métier). "
            "Le widget appelle le repository, jamais http.get directement dans build. "
            "Documente le contrat JSON (champs) pour fromJson. "
            "Pour révision 14 déc : cite GET + JSON + status 200."
        ),
        code=(
            "// GET https://api.exemple.fr/v1/courses/42\n"
            "// Réponse 200: {\"id\":42,\"title\":\"Dart\"}\n\n"
            "Future<Course> fetchCourse(int id) async {\n"
            "  final res = await http.get(\n"
            "    Uri.parse('https://api.exemple.fr/v1/courses/$id'),\n"
            "  );\n"
            "  if (res.statusCode == 200) {\n"
            "    return Course.fromJson(\n"
            "      jsonDecode(res.body) as Map<String, dynamic>,\n"
            "    );\n"
            "  }\n"
            "  throw Exception('Course introuvable');\n"
            "}\n"
        ),
        extra_code=(
            "headers: {\n"
            "  'Authorization': 'Bearer $token',\n"
            "  'Accept': 'application/json',\n"
            "},\n"
        ),
        lines=[
            ("GET .../courses/$id", "Ressource unique par identifiant."),
            ("Authorization: Bearer", "Jeton d'authentification courant."),
            ("Course.fromJson(...)", "Objet métier depuis réponse REST."),
            ("throw Exception(...)", "Échec métier si non 200."),
        ],
        errors=[
            "Mélanger logique UI et URL en dur partout.",
            "Ignorer 401/403 (non authentifié).",
            "POST sans Content-Type application/json.",
            "Parser JSON sans adapter aux changements d'API.",
        ],
        practices=[
            "Classe ApiConstants avec baseUrl.",
            "Repository par domaine (CourseRepository).",
            "Gérer pagination plus tard (query ?page=).",
            "Aligner noms de champs JSON avec le backend.",
        ],
        question="Quel verbe HTTP utilise-t-on généralement pour lire une ressource sans la modifier ?",
        source="https://docs.flutter.dev/cookbook/networking/fetch-data",
    ),
    "FutureBuilder": _lesson(
        intro=(
            "FutureBuilder construit automatiquement l'UI selon l'état d'un Future : "
            "en attente, terminé avec données, ou en erreur. Idéal pour afficher un loader "
            "puis une liste issue d'une API — question fréquente à l'examen Flutter."
        ),
        analogy=(
            "Un panneau d'affichage en gare : « En cours de mise à jour », puis les horaires, "
            "ou « Service interrompu » en cas de problème."
        ),
        definition=(
            "FutureBuilder<T> : widget dont builder reçoit AsyncSnapshot<T> avec connectionState, "
            "data, error selon l'avancement du future."
        ),
        definitions=[
            {"term": "AsyncSnapshot", "definition": "Instantané : waiting, done ; hasData, hasError."},
            {"term": "ConnectionState.waiting", "definition": "Future pas encore complété — afficher loader."},
        ],
        explanation=(
            "Crée le Future une fois (initState ou variable finale hors build) : "
            "late final Future<List<Course>> _future = fetchCourses(); "
            "FutureBuilder(future: _future, builder: (context, snapshot) { ... }). "
            "if (snapshot.connectionState == ConnectionState.waiting) return CircularProgressIndicator(); "
            "if (snapshot.hasError) return Text('Erreur'); "
            "if (!snapshot.hasData) return Text('Vide'); "
            "return ListView(... snapshot.data! ...). "
            "Recréer le future dans build relance la requête à chaque rebuild — anti-pattern."
        ),
        code=(
            "FutureBuilder<List<Course>>(\n"
            "  future: fetchCourses(),\n"
            "  builder: (context, snapshot) {\n"
            "    if (snapshot.connectionState == ConnectionState.waiting) {\n"
            "      return const Center(child: CircularProgressIndicator());\n"
            "    }\n"
            "    if (snapshot.hasError) {\n"
            "      return Center(child: Text('Erreur: ${snapshot.error}'));\n"
            "    }\n"
            "    final courses = snapshot.data ?? [];\n"
            "    return ListView.builder(\n"
            "      itemCount: courses.length,\n"
            "      itemBuilder: (_, i) => ListTile(title: Text(courses[i].title)),\n"
            "    );\n"
            "  },\n"
            ")\n"
        ),
        extra_code=(
            "class _PageState extends State<CoursesPage> {\n"
            "  late final Future<List<Course>> _coursesFuture;\n"
            "  @override\n"
            "  void initState() {\n"
            "    super.initState();\n"
            "    _coursesFuture = fetchCourses();\n"
            "  }\n"
            "}\n"
        ),
        lines=[
            ("FutureBuilder<List<Course>>", "Type générique du résultat attendu."),
            ("ConnectionState.waiting", "Branche chargement."),
            ("snapshot.hasError", "Branche erreur réseau ou parsing."),
            ("snapshot.data ?? []", "Données avec repli liste vide."),
        ],
        errors=[
            "fetchCourses() appelé directement dans build à chaque frame.",
            "Oublier le cas hasError (écran bloqué ou vide).",
            "snapshot.data! sans vérifier hasData.",
            "Pas d'UI pour liste vide.",
        ],
        practices=[
            "Future initialisé dans initState.",
            "Trois états UI : loading, error, success.",
            "Bouton réessayer sur erreur.",
            "Extraire le builder en méthode pour lisibilité.",
        ],
        question="Pourquoi ne faut-il pas créer le Future dans build() sans précaution ?",
        source="https://api.flutter.dev/flutter/widgets/FutureBuilder-class.html",
    ),
    "Chargement des données": _lesson(
        intro=(
            "Charger des données distantes ou locales suit un cycle : déclencher la requête, "
            "afficher un état de chargement, puis les données ou un message d'erreur. "
            "Ce pattern structure quasiment tout écran « liste » à l'examen."
        ),
        analogy=(
            "Commander un repas en ligne : confirmation (loading), plat livré (success), "
            "ou restaurant fermé (error avec autre choix)."
        ),
        definition=(
            "Chargement des données : orchestration async avec états loading / success / error "
            "reflétés dans l'UI (FutureBuilder, setState, ou state management)."
        ),
        definitions=[
            {"term": "État loading", "definition": "Requête en cours ; spinner ou skeleton."},
            {"term": "Empty state", "definition": "Succès mais liste vide ; message dédié."},
        ],
        explanation=(
            "Avec setState : _loading = true → await fetch → _data = result → _loading = false. "
            "Avec FutureBuilder : le snapshot gère waiting/done. "
            "Toujours montrer quelque chose à l'utilisateur (jamais écran blanc prolongé). "
            "Pull-to-refresh (RefreshIndicator) recharge les données. "
            "Cache local (module 14) peut afficher d'abord les données stockées puis rafraîchir. "
            "Checklist examen : loader visible < 3 s typiquement, message si échec."
        ),
        code=(
            "class _CoursesState extends State<CoursesPage> {\n"
            "  bool _loading = true;\n"
            "  List<Course> _courses = [];\n"
            "  String? _error;\n\n"
            "  @override\n"
            "  void initState() {\n"
            "    super.initState();\n"
            "    _load();\n"
            "  }\n\n"
            "  Future<void> _load() async {\n"
            "    setState(() {\n"
            "      _loading = true;\n"
            "      _error = null;\n"
            "    });\n"
            "    try {\n"
            "      final data = await fetchCourses();\n"
            "      if (!mounted) return;\n"
            "      setState(() {\n"
            "        _courses = data;\n"
            "        _loading = false;\n"
            "      });\n"
            "    } catch (e) {\n"
            "      if (!mounted) return;\n"
            "      setState(() {\n"
            "        _error = e.toString();\n"
            "        _loading = false;\n"
            "      });\n"
            "    }\n"
            "  }\n"
            "}\n"
        ),
        extra_code=(
            "if (_loading) return const Center(child: CircularProgressIndicator());\n"
            "if (_error != null) return Text(_error!);\n"
            "if (_courses.isEmpty) return const Text('Aucun cours');\n"
        ),
        lines=[
            ("_loading = true", "Début du chargement."),
            ("await fetchCourses()", "Appel réseau async."),
            ("if (!mounted) return;", "Évite setState après pop."),
            ("_error = e.toString()", "Capture l'échec pour l'UI."),
        ],
        errors=[
            "Écran vide pendant le chargement sans indicateur.",
            "Pas de gestion d'erreur (exception non catchée).",
            "setState après que l'utilisateur a quitté la page.",
            "Traiter liste vide comme une erreur sans message.",
        ],
        practices=[
            "Trois branches UI distinctes dans build.",
            "Bouton « Réessayer » sur erreur.",
            "Pull-to-refresh pour recharger.",
            "Séparer fetch dans un service testable.",
        ],
        question="Quels sont les trois états UI minimaux lors d'un chargement réseau ?",
        source="https://docs.flutter.dev/cookbook/networking/fetch-data",
    ),
    "Gestion des erreurs réseau": _lesson(
        intro=(
            "Le réseau échoue souvent : pas de connexion, timeout, erreur 500, JSON invalide. "
            "Une bonne application Flutter anticipe ces cas et informe l'utilisateur sans planter."
        ),
        analogy=(
            "GPS qui propose un itinéraire alternatif quand la route principale est barrée, "
            "au lieu de s'arrêter au milieu de l'autoroute."
        ),
        definition=(
            "Gestion des erreurs réseau : try/catch autour des appels, analyse statusCode, "
            "messages utilisateur compréhensibles et option de nouvelle tentative."
        ),
        definitions=[
            {"term": "Timeout", "definition": "Délai dépassé sans réponse serveur."},
            {"term": "Retry", "definition": "Nouvelle tentative contrôlée après échec."},
        ],
        explanation=(
            "Enveloppe await http.get dans try/catch (SocketException, FormatException). "
            "Si statusCode == 401, rediriger vers login ; si 500, message générique. "
            "Évite d'afficher stack trace à l'utilisateur final. "
            "debugPrint ou logger pour les développeurs. "
            "Future.timeout(Duration(seconds: 10)) limite l'attente. "
            "Pour l'examen : décrire que faire si statusCode != 200 et si jsonDecode échoue."
        ),
        code=(
            "Future<Course?> loadCourseSafe(int id) async {\n"
            "  try {\n"
            "    final res = await http\n"
            "        .get(Uri.parse('https://example.com/courses/$id'))\n"
            "        .timeout(const Duration(seconds: 10));\n"
            "    if (res.statusCode == 200) {\n"
            "      return Course.fromJson(\n"
            "        jsonDecode(res.body) as Map<String, dynamic>,\n"
            "      );\n"
            "    }\n"
            "    throw HttpException('Code ${res.statusCode}');\n"
            "  } on FormatException {\n"
            "    throw Exception('Réponse JSON invalide');\n"
            "  } catch (e) {\n"
            "    throw Exception('Réseau indisponible');\n"
            "  }\n"
            "}\n"
        ),
        extra_code=(
            "ElevatedButton(\n"
            "  onPressed: _load,\n"
            "  child: const Text('Réessayer'),\n"
            ")\n"
        ),
        lines=[
            (".timeout(const Duration(seconds: 10))", "Limite le temps d'attente."),
            ("statusCode == 200", "Succès HTTP avant parsing."),
            ("on FormatException", "JSON mal formé."),
            ("throw Exception('Réseau...')", "Message métier pour l'UI."),
        ],
        errors=[
            "Laisser l'exception remonter jusqu'au crash de l'app.",
            "Afficher « Exception: ... » brut à l'utilisateur.",
            "Ignorer les codes 401/403.",
            "Pas de bouton retry après échec.",
        ],
        practices=[
            "Messages en français simple.",
            "Distinguer erreur réseau et erreur métier.",
            "Timeout sur toutes les requêtes critiques.",
            "Tester en mode avion sur émulateur.",
        ],
        question="Que faire si response.statusCode vaut 404 ?",
        source="https://docs.flutter.dev/cookbook/networking/fetch-data",
    ),
    # ── Module 14 : Persistance et architecture ────────────────────────────
    "Stockage local": _lesson(
        intro=(
            "Le stockage local conserve des données sur l'appareil sans connexion permanente au serveur. "
            "Flutter propose plusieurs options selon la complexité : préférences clé-valeur, "
            "bases SQL, fichiers. Choisir la bonne couche est un thème d'architecture à l'examen."
        ),
        analogy=(
            "Un carnet de notes dans la poche plutôt qu'un appel téléphonique à chaque fois "
            "que tu veux te souvenir d'un numéro."
        ),
        definition=(
            "Persistance locale : sauvegarde on-device lisible après fermeture de l'app ; "
            "accès asynchrone via plugins (shared_preferences, sqflite, path_provider)."
        ),
        definitions=[
            {"term": "On-device", "definition": "Données stockées dans le sandbox de l'application."},
            {"term": "Async", "definition": "Lecture/écriture non bloquante via Future."},
        ],
        explanation=(
            "docs.flutter.dev/cookbook/persistence : petite config → SharedPreferences ; "
            "données relationnelles → SQLite (sqflite) ; fichiers binaires → path_provider + File. "
            "Ne stocke pas de mots de passe en clair. "
            "Pour tokens sensibles, envisager flutter_secure_storage en production. "
            "À l'oral du 14 déc : cite deux solutions et un cas d'usage pour chacune."
        ),
        code=(
            "import 'package:shared_preferences/shared_preferences.dart';\n\n"
            "Future<void> saveTheme(bool dark) async {\n"
            "  final prefs = await SharedPreferences.getInstance();\n"
            "  await prefs.setBool('dark_mode', dark);\n"
            "}\n"
        ),
        extra_code=(
            "// SQLite (sqflite) pour tables relationnelles :\n"
            "// await database.insert('notes', {'text': 'Révision Flutter'});\n"
        ),
        lines=[
            ("SharedPreferences.getInstance()", "Accès singleton async aux prefs."),
            ("setBool('dark_mode', dark)", "Écriture clé-valeur."),
            ("sqflite / SQLite", "Alternative pour données structurées."),
            ("await ...", "Toutes les opérations I/O sont async."),
        ],
        errors=[
            "Stocker de gros JSON dans SharedPreferences.",
            "Oublier await sur getInstance ou set.",
            "Données sensibles non chiffrées.",
            "Requêtes SQL synchrones sur le thread UI.",
        ],
        practices=[
            "Choisir la technologie selon la forme des données.",
            "Encapsuler dans un repository LocalStorage.",
            "Migrations de schéma pour SQLite.",
            "Tester persistance après redémarrage simulateur.",
        ],
        question="Cite deux mécanismes de stockage local Flutter et leur usage typique.",
        source="https://docs.flutter.dev/cookbook/persistence",
    ),
    "SharedPreferences": _lesson(
        intro=(
            "SharedPreferences stocke de petites valeurs primitives (String, int, bool, double, "
            "List<String>) associées à des clés. C'est la solution la plus simple pour thème, "
            "langue, token léger ou flag « tutoriel vu »."
        ),
        analogy=(
            "Des post-it collés sur le frigo : une idée par post-it, facile à lire et à remplacer, "
            "mais inadapté pour un roman entier."
        ),
        definition=(
            "SharedPreferences : API clé-valeur persistante sur mobile/desktop via le plugin "
            "shared_preferences ; getInstance() asynchrone."
        ),
        definitions=[
            {"term": "getString / setString", "definition": "Lecture/écriture de chaînes."},
            {"term": "??", "definition": "Opérateur pour valeur par défaut si get retourne null."},
        ],
        explanation=(
            "Cookbook key-value : final prefs = await SharedPreferences.getInstance(); "
            "await prefs.setString('username', 'Awa'); final name = prefs.getString('username') ?? 'Invité'; "
            "remove et clear pour maintenance. "
            "Pas thread-safe pour gros volumes — prévoir un service qui centralise les clés. "
            "Définis des constantes _kDarkModeKey pour éviter les fautes de frappe."
        ),
        code=(
            "Future<String> loadUsername() async {\n"
            "  final prefs = await SharedPreferences.getInstance();\n"
            "  return prefs.getString('username') ?? 'Étudiant';\n"
            "}\n\n"
            "Future<void> saveUsername(String name) async {\n"
            "  final prefs = await SharedPreferences.getInstance();\n"
            "  await prefs.setString('username', name);\n"
            "}\n"
        ),
        extra_code=(
            "await prefs.setBool('onboarding_done', true);\n"
            "final done = prefs.getBool('onboarding_done') ?? false;\n"
        ),
        lines=[
            ("await SharedPreferences.getInstance()", "Obtenir l'instance."),
            ("getString('username') ?? 'Étudiant'", "Lecture avec défaut."),
            ("await prefs.setString(...)", "Écriture persistante."),
            ("setBool / getBool", "Flags booléens."),
        ],
        errors=[
            "Clés en dur différentes entre lecture et écriture.",
            "Stocker un objet complexe sans jsonEncode.",
            "Oublier await (prefs non prêt).",
            "Utiliser SharedPreferences comme base de cours complète.",
        ],
        practices=[
            "Classe PrefsKeys avec static const pour chaque clé.",
            "Repository UserPrefs isolant l'accès.",
            "Valeurs par défaut avec ??.",
            "Tester clear au logout.",
        ],
        question="SharedPreferences convient-il pour une base de milliers de lignes relationnelles ?",
        source="https://docs.flutter.dev/cookbook/persistence/key-value",
    ),
    "SQLite": _lesson(
        intro=(
            "SQLite est un moteur SQL embarqué idéal pour tables, jointures et requêtes structurées "
            "hors ligne. Le package sqflite est la référence Flutter pour ouvrir une base, "
            "exécuter insert/select et gérer les versions de schéma."
        ),
        analogy=(
            "Un classeur à fiches reliées par des numéros : tu peux chercher, trier et filtrer "
            "sans tout charger en mémoire d'un coup."
        ),
        definition=(
            "SQLite : SGBD relationnel local ; sqflite expose Database via openDatabase, "
            "rawInsert, query, batch."
        ),
        definitions=[
            {"term": "openDatabase", "definition": "Ouvre ou crée le fichier .db avec version et onCreate."},
            {"term": "Migration", "definition": "onUpgrade modifie le schéma quand version augmente."},
        ],
        explanation=(
            "docs.flutter.dev/cookbook/persistence/sqlite : onCreate exécute CREATE TABLE. "
            "await db.insert('items', {'name': 'Dart', 'score': 18}); "
            "final rows = await db.query('items', orderBy: 'score DESC'); "
            "Utilise un DatabaseHelper singleton. "
            "Toutes les opérations en async. "
            "À l'examen : quand préférer SQLite à SharedPreferences (relations, volume)."
        ),
        code=(
            "await db.insert(\n"
            "  'courses',\n"
            "  {'title': 'Flutter', 'module': 11},\n"
            "  conflictAlgorithm: ConflictAlgorithm.replace,\n"
            ");\n\n"
            "final rows = await db.query('courses', where: 'module = ?', whereArgs: [11]);\n"
        ),
        extra_code=(
            "final db = await openDatabase(\n"
            "  path,\n"
            "  version: 1,\n"
            "  onCreate: (db, version) async {\n"
            "    await db.execute(\n"
            "      'CREATE TABLE courses(id INTEGER PRIMARY KEY, title TEXT)',\n"
            "    );\n"
            "  },\n"
            ");\n"
        ),
        lines=[
            ("openDatabase(..., onCreate: ...)", "Création initiale des tables."),
            ("db.insert('courses', {...})", "Ajout d'une ligne."),
            ("db.query(..., where: 'module = ?')", "Sélection paramétrée."),
            ("ConflictAlgorithm.replace", "Écrase en cas de conflit de clé."),
        ],
        errors=[
            "Schéma sans version ni onUpgrade.",
            "SQL concaténé (injection) au lieu de whereArgs.",
            "Ouvrir la base à chaque requête sans singleton.",
            "Opérations lourdes sans async.",
        ],
        practices=[
            "DatabaseHelper avec instance unique.",
            "Constantes pour noms de tables/colonnes.",
            "Migrations testées à chaque bump de version.",
            "Repository entre UI et SQL.",
        ],
        question="Quand préférer SQLite plutôt que SharedPreferences ?",
        source="https://docs.flutter.dev/cookbook/persistence/sqlite",
    ),
    "Organisation du code": _lesson(
        intro=(
            "Une application Flutter dépasse vite quelques centaines de lignes. "
            "Organiser le code en dossiers par responsabilité (features, widgets, services, models) "
            "facilite la révision examen et le travail en équipe."
        ),
        analogy=(
            "Des tiroirs étiquetés dans un atelier : tu retrouves l'outil sans fouiller toute la pièce."
        ),
        definition=(
            "Organisation du code : structure de répertoires lib/ reflétant domaines métier "
            "et couches techniques (UI, données, modèles)."
        ),
        definitions=[
            {"term": "feature", "definition": "Dossier regroupant écrans, widgets et logique d'un domaine."},
            {"term": "lib/main.dart", "definition": "Point d'entrée minimal ; délègue à app/ ou features/."},
        ],
        explanation=(
            "Structure courante : lib/main.dart, lib/app.dart (MaterialApp), "
            "lib/features/auth/, lib/features/courses/, lib/models/, lib/services/, lib/widgets/. "
            "Un fichier = une classe widget principale ou un service. "
            "docs.flutter.dev/perf/best-practices recommande des fichiers courts et focalisés. "
            "Pour l'examen projet : explique où tu placerais l'API, les modèles et les pages."
        ),
        code=(
            "// lib/\n"
            "//   main.dart\n"
            "//   app.dart\n"
            "//   features/courses/\n"
            "//     course_list_page.dart\n"
            "//     course_detail_page.dart\n"
            "//   models/course.dart\n"
            "//   services/course_api.dart\n"
        ),
        extra_code=(
            "import 'package:learning_studio/features/courses/course_list_page.dart';\n"
            "import 'package:learning_studio/services/course_api.dart';\n"
        ),
        lines=[
            ("features/courses/", "Écrans du domaine cours."),
            ("models/course.dart", "Entité métier + fromJson."),
            ("services/course_api.dart", "Appels HTTP."),
            ("main.dart léger", "runApp(MyApp()) seulement."),
        ],
        errors=[
            "Tout le code dans main.dart (2000+ lignes).",
            "Imports circulaires entre features.",
            "Noms de fichiers sans snake_case.",
            "Mélanger français/anglais dans les chemins sans cohérence.",
        ],
        practices=[
            "Barrel files optionnels pour exports propres.",
            "Nom de fichier = nom du widget principal.",
            "README ou commentaire de structure pour l'oral.",
            "Refactorer dès que main.dart dépasse ~100 lignes.",
        ],
        question="Pourquoi éviter un seul fichier main.dart géant ?",
        source="https://docs.flutter.dev/perf/best-practices",
    ),
    "Séparation des responsabilités": _lesson(
        intro=(
            "Chaque couche a un rôle : l'UI affiche, les services parlent au réseau ou au disque, "
            "les modèles représentent les données. Mélanger ces rôles complique tests et examen blanc."
        ),
        analogy=(
            "Restaurant : cuisiniers (services), serveurs (UI), fiches recettes (modèles) — "
            "chacun ne fait pas le travail des autres."
        ),
        definition=(
            "Séparation des responsabilités (SoC) : découpler présentation, logique métier "
            "et accès aux données pour limiter couplage et duplication."
        ),
        definitions=[
            {"term": "Couche présentation", "definition": "Widgets, pages, navigation."},
            {"term": "Couche données", "definition": "API, SQLite, SharedPreferences."},
        ],
        explanation=(
            "docs.flutter.dev/app-architecture décrit UI → domain/state → data. "
            "Un widget ne doit pas contenir Uri.parse + http.get + parsing JSON + ListView. "
            "CourseRepository.fetchAll() retourne Future<List<Course>> ; la page appelle le repo. "
            "Facilite les tests unitaires sur fromJson et repositories. "
            "À l'oral 14 déc : « Où placer un appel HTTP ? » → service/repository, pas build."
        ),
        code=(
            "class CourseRepository {\n"
            "  CourseRepository(this._api);\n"
            "  final CourseApi _api;\n\n"
            "  Future<List<Course>> getAll() => _api.fetchCourses();\n"
            "}\n\n"
            "// Dans la page :\n"
            "// final courses = await repository.getAll();\n"
        ),
        extra_code=(
            "class CoursesPage extends StatelessWidget {\n"
            "  const CoursesPage({super.key, required this.repository});\n"
            "  final CourseRepository repository;\n"
            "  // build appelle repository, affiche FutureBuilder\n"
            "}\n"
        ),
        lines=[
            ("CourseRepository", "Façade métier pour les cours."),
            ("CourseApi", "Détails HTTP isolés."),
            ("getAll()", "API simple pour l'UI."),
            ("Page reçoit repository", "Injection de dépendance légère."),
        ],
        errors=[
            "http.get directement dans build().",
            "Modèle Course importé partout avec logique UI dedans.",
            "Duplication du parsing JSON dans chaque écran.",
            "God class qui fait tout.",
        ],
        practices=[
            "Une raison de changer par classe.",
            "Interfaces pour tester avec faux repository.",
            "Widgets minces, services épais en logique I/O.",
            "Diagramme couches pour révision.",
        ],
        question="Où placer idéalement un appel HTTP dans une app structurée ?",
        source="https://docs.flutter.dev/app-architecture",
    ),
    "Introduction à Provider": _lesson(
        intro=(
            "Provider est un package de gestion d'état recommandé pour débuter : il s'appuie sur "
            "InheritedWidget pour partager des modèles (ChangeNotifier) dans l'arbre sans "
            "propager manuellement les callbacks à chaque niveau."
        ),
        analogy=(
            "Un tableau d'affichage central dans le hall : toutes les salles (widgets) "
            "consultent la même information mise à jour."
        ),
        definition=(
            "Provider : mécanisme d'injection et d'écoute d'état ; ChangeNotifierProvider "
            "fournit un modèle ; context.watch/read accède aux données."
        ),
        definitions=[
            {"term": "ChangeNotifier", "definition": "Classe notifiant les listeners lorsque l'état change."},
            {"term": "context.watch<T>()", "definition": "S'abonne aux changements et rebuild le widget."},
        ],
        explanation=(
            "docs.flutter.dev/data-and-backend/state-mgmt/simple : "
            "ChangeNotifierProvider(create: (_) => CartModel(), child: MyApp()). "
            "Modèle extends ChangeNotifier { void add() { ... notifyListeners(); } }. "
            "Dans build : context.watch<CartModel>().items. "
            "context.read pour actions sans rebuild (bouton). "
            "Pour l'examen : cite Provider comme alternative à setState global."
        ),
        code=(
            "class CounterModel extends ChangeNotifier {\n"
            "  int value = 0;\n"
            "  void increment() {\n"
            "    value++;\n"
            "    notifyListeners();\n"
            "  }\n"
            "}\n\n"
            "ChangeNotifierProvider(\n"
            "  create: (_) => CounterModel(),\n"
            "  child: const MyApp(),\n"
            ")\n"
        ),
        extra_code=(
            "final counter = context.watch<CounterModel>();\n"
            "Text('${counter.value}');\n"
            "context.read<CounterModel>().increment();\n"
        ),
        lines=[
            ("extends ChangeNotifier", "Modèle observable."),
            ("notifyListeners()", "Prévient les widgets abonnés."),
            ("ChangeNotifierProvider", "Enregistre le modèle dans l'arbre."),
            ("context.watch<CounterModel>()", "Rebuild si value change."),
        ],
        errors=[
            "Oublier notifyListeners() après mutation.",
            "watch trop haut (tout l'app rebuild).",
            "Logique HTTP lourde dans ChangeNotifier sans séparation.",
            "Provider absent au-dessus du widget qui read.",
        ],
        practices=[
            "Modèles focalisés (un par domaine).",
            "read dans callbacks, watch pour affichage.",
            "MultiProvider si plusieurs modèles racine.",
            "Tester le modèle sans widget.",
        ],
        question="Quel rôle joue notifyListeners() dans Provider ?",
        source="https://docs.flutter.dev/data-and-backend/state-mgmt/simple",
    ),
    "Introduction à Riverpod": _lesson(
        intro=(
            "Riverpod (évolution de Provider) apporte une gestion d'état compile-safe, "
            "testable sans BuildContext pour la lecture, et un système de providers composables. "
            "Cite-le à l'oral comme montée en gamme après Provider."
        ),
        analogy=(
            "Un réseau de robinets étiquetés : chaque provider distribue une donnée ; "
            "tu t'abonnes au robinet dont tu as besoin sans traîner un tuyau unique partout."
        ),
        definition=(
            "Riverpod : package flutter_riverpod ; providers déclaratifs (Provider, StateProvider, "
            "NotifierProvider) consommés via ref.watch dans ConsumerWidget."
        ),
        definitions=[
            {"term": "StateProvider", "definition": "État simple mutable via ref.state++."},
            {"term": "ConsumerWidget", "definition": "Widget accédant aux providers via WidgetRef ref."},
        ],
        explanation=(
            "riverpod.dev : ProviderScope enveloppe l'app. "
            "final counterProvider = StateProvider<int>((ref) => 0); "
            "Dans Consumer : final count = ref.watch(counterProvider); "
            "ref.read(counterProvider.notifier).state++. "
            "Pas de dépendance au context pour les tests unitaires sur providers. "
            "Examen : nommer un avantage (tests, sécurité compile) sans tout implémenter."
        ),
        code=(
            "import 'package:flutter_riverpod/flutter_riverpod.dart';\n\n"
            "final examScoreProvider = StateProvider<int>((ref) => 0);\n\n"
            "class ScoreView extends ConsumerWidget {\n"
            "  const ScoreView({super.key});\n"
            "  @override\n"
            "  Widget build(BuildContext context, WidgetRef ref) {\n"
            "    final score = ref.watch(examScoreProvider);\n"
            "    return Text('Score: $score');\n"
            "  }\n"
            "}\n"
        ),
        extra_code=(
            "void main() {\n"
            "  runApp(const ProviderScope(child: MyApp()));\n"
            "}\n"
        ),
        lines=[
            ("ProviderScope", "Racine Riverpod."),
            ("StateProvider<int>", "État entier réactif."),
            ("ref.watch(examScoreProvider)", "Écoute les changements."),
            ("ConsumerWidget", "Build avec WidgetRef."),
        ],
        errors=[
            "Oublier ProviderScope à la racine.",
            "Mélanger Provider package et Riverpod sans stratégie.",
            "Tout état global inutilement.",
            "watch dans initState (utiliser ref.listen ou post-frame).",
        ],
        practices=[
            "Providers par feature.",
            "Tests unitaires ref.read sur providers.",
            "Documenter pourquoi Riverpod vs setState.",
            "Apprendre Provider d'abord, Riverpod ensuite.",
        ],
        question="Cite un avantage de Riverpod par rapport à Provider classique.",
        source="https://riverpod.dev",
    ),
    "Bonnes pratiques": _lesson(
        intro=(
            "Effective Dart et les guides Flutter définissent des conventions : nommage, const, "
            "immutabilité, widgets petits, gestion async, respect du linter. "
            "Les suivre améliore note à l'examen et qualité en entreprise."
        ),
        analogy=(
            "Règles d'hygiène en cuisine professionnelle : ce n'est pas optionnel si tu veux "
            "un plat sûr et reproductible."
        ),
        definition=(
            "Bonnes pratiques : ensemble de conventions (style, architecture, performance) "
            "pour code Dart/Flutter lisible, maintenable et efficient."
        ),
        definitions=[
            {"term": "const", "definition": "Constructeurs/widgets constants pour moins de rebuilds."},
            {"term": "analyzer / linter", "definition": "Outils signalant code mort, imports inutiles, etc."},
        ],
        explanation=(
            "dart.dev/effective-dart : noms clairs, fichiers courts, éviter les abréviations. "
            "docs.flutter.dev/perf/best-practices : const widgets, ListView.builder pour longues listes, "
            "éviter opérations lourdes dans build. "
            "Préfixe _ pour privé. "
            "format avec dart format. "
            "Pour le 14 décembre, prépare trois pratiques à citer à l'oral avec exemple."
        ),
        code=(
            "class TitleText extends StatelessWidget {\n"
            "  const TitleText(this.label, {super.key});\n"
            "  final String label;\n"
            "  @override\n"
            "  Widget build(BuildContext context) => Text(label);\n"
            "}\n"
        ),
        extra_code=(
            "ListView.builder(\n"
            "  itemCount: items.length,\n"
            "  itemBuilder: (context, index) => ListTile(title: Text(items[index])),\n"
            ")\n"
        ),
        lines=[
            ("const TitleText(...)", "Widget immutable optimisé."),
            ("final String label", "Champ immuable."),
            ("ListView.builder", "Listes longues performantes."),
            ("dart format", "Style uniforme."),
        ],
        errors=[
            "God widget de 800 lignes.",
            "Ignorer les warnings analyzer avant rendu.",
            "print en production au lieu de debugPrint/logging.",
            "setState massif sans découpage.",
        ],
        practices=[
            "Lire les hints du linter dans VS Code / Android Studio.",
            "const partout où possible.",
            "Widgets < 200 lignes, extraire sous-composants.",
            "Revue code comme à l'oral d'examen.",
        ],
        question="Cite trois bonnes pratiques Flutter pour la performance UI.",
        source="https://dart.dev/effective-dart",
    ),
    # ── Module 15 : Révisions et préparation à l'examen ────────────────────
    "Révision générale de Dart": _lesson(
        intro=(
            "À deux jours de l'épreuve du 14 décembre 2026, consolide les piliers Dart : variables "
            "et null safety, contrôle de flux, fonctions, collections, async/Future, et syntaxe de base. "
            "L'objectif n'est pas de relire tout le cours, mais de re-activer chaque compétence par un mini-code."
        ),
        analogy=(
            "Échauffement complet avant un match : chaque muscle (thème) bouge une fois "
            "pour vérifier qu'il répond."
        ),
        definition=(
            "Révision générale Dart : parcours transversal dart.dev/language couvrant types, "
            "branches, boucles, fonctions, collections, null safety et async."
        ),
        definitions=[
            {"term": "Null safety", "definition": "Types non-nullables par défaut ; ? et ! pour nullable."},
            {"term": "Future", "definition": "Valeur disponible plus tard ; utilisé avec async/await."},
        ],
        explanation=(
            "Plan 90 minutes : (1) écrire main + variables final/const ; (2) if/switch + for-in sur une List ; "
            "(3) une fonction avec paramètres nommés ; (4) une classe simple avec constructeur ; "
            "(5) try/catch + Future avec await. "
            "Utilise le Code Lab de la plateforme pour chaque bloc. "
            "Fiche une notion par carte : définition + 3 lignes de code. "
            "Demande au professeur IA une question piège par thème."
        ),
        code=(
            "void main() async {\n"
            "  final nums = <int>[1, 2, 3, 4];\n"
            "  final evens = nums.where((n) => n.isEven).toList();\n"
            "  print(evens);\n"
            "  final msg = await Future.value('Dart OK');\n"
            "  print(msg);\n"
            "}\n"
        ),
        extra_code=(
            "String label(int score) => score >= 10 ? 'Admis' : 'À revoir';\n"
        ),
        lines=[
            ("<int>[1, 2, 3, 4]", "List typée."),
            (".where((n) => n.isEven)", "Filtrage fonctionnel."),
            ("async { ... await ... }", "Programme asynchrone."),
            ("Future.value('Dart OK')", "Future immédiat pour test."),
        ],
        errors=[
            "Révision passive sans coder.",
            "Sauter null safety et async (souvent à l'examen).",
            "Confondre var et dynamic.",
            "Oublier les types de retour des fonctions.",
        ],
        practices=[
            "Un exercice écrit par thème par jour.",
            "Chronométrer 15 min par mini-quiz.",
            "Corriger les erreurs compiler à la main.",
            "Relire dart.dev/language/variables et /functions.",
        ],
        question="Quels cinq thèmes Dart prioriserais-tu la veille de l'examen ?",
        source="https://dart.dev/language",
    ),
    "Révision de la POO": _lesson(
        intro=(
            "La POO Dart combine classes, constructeurs, héritage (extends), interfaces (implements), "
            "mixins (with) et encapsulation (_ privé). L'examen peut demander un petit diagramme "
            "ou un code de hiérarchie."
        ),
        analogy=(
            "Réviser les règles d'un sport collectif avant la finale : positions, passes autorisées, fautes."
        ),
        definition=(
            "Révision POO : maîtriser déclaration de classe, instances, héritage, override, "
            "factory, et distinction extends / implements / with."
        ),
        definitions=[
            {"term": "extends", "definition": "Héritage d'implémentation ; super appelle le parent."},
            {"term": "mixin", "definition": "Code réutilisable ajouté avec with sans héritage multiple classique."},
        ],
        explanation=(
            "Écris Animal avec parler(), puis Chien extends Animal @override. "
            "Ajoute mixin Flyer avec voler() sur une autre branche. "
            "Rappelle : tout objet hérite d'Object ; == et hashCode si besoin (hors scope minimal). "
            "Entraînement oral : explique pourquoi Dart n'a pas l'héritage multiple de classes mais "
            "autorise plusieurs mixins. "
            "Revois constructeurs nommés et initializers list."
        ),
        code=(
            "class Animal {\n"
            "  String name;\n"
            "  Animal(this.name);\n"
            "  void speak() => print('$name fait un bruit');\n"
            "}\n\n"
            "class Dog extends Animal {\n"
            "  Dog(super.name);\n"
            "  @override\n"
            "  void speak() => print('$name aboie');\n"
            "}\n"
        ),
        extra_code=(
            "mixin Swimmer {\n"
            "  void swim() => print('nage');\n"
            "}\n"
            "class Duck extends Animal with Swimmer {}\n"
        ),
        lines=[
            ("class Animal", "Classe de base."),
            ("extends Animal", "Héritage."),
            ("@override void speak()", "Redéfinition."),
            ("with Swimmer", "Composition par mixin."),
        ],
        errors=[
            "Confondre implements (contrat) et extends (héritage).",
            "Oublier super dans constructeur enfant.",
            "Champs non initialisés non-nullable.",
            "Mélanger terminologie Java incorrecte pour Dart.",
        ],
        practices=[
            "Schéma UML simple sur papier.",
            "Une hiérarchie + un mixin en 20 lignes.",
            "Expliquer override à voix haute.",
            "dart.dev/language/classes en référence.",
        ],
        question="Différence entre extends, implements et with en Dart ?",
        source="https://dart.dev/language/classes",
    ),
    "Révision de Flutter": _lesson(
        intro=(
            "Côté Flutter, l'examen attend MaterialApp, Scaffold, layouts (Row/Column/ListView), "
            "navigation, formulaires, état (setState), et chargement async (FutureBuilder). "
            "Reconstruis mentalement un écran complet type « liste de cours »."
        ),
        analogy=(
            "Check-list de décollage pilote : chaque instrument (widget) vérifié avant le jour J."
        ),
        definition=(
            "Révision Flutter : composition de widgets, contraintes de layout, interactivité, "
            "navigation Navigator, formulaires, données réseau et bonnes pratiques UI."
        ),
        definitions=[
            {"term": "Widget tree", "definition": "Hiérarchie de widgets de runApp jusqu'aux feuilles."},
            {"term": "Constraints", "definition": "Règles min/max passées parent → enfant dans le layout."},
        ],
        explanation=(
            "Exercice chrono 45 min : MaterialApp → Scaffold (AppBar, body) → FutureBuilder → ListView. "
            "Ajoute un tap → Navigator.push vers détail avec paramètre id. "
            "Vérifie overflow Column (Expanded/ListView). "
            "Revois différences ElevatedButton / TextField / TextFormField. "
            "Trace l'arbre widgets sur papier — compétence oral fréquente."
        ),
        code=(
            "MaterialApp(\n"
            "  home: Scaffold(\n"
            "    appBar: AppBar(title: const Text('Révision Flutter')),\n"
            "    body: const Center(child: Text('14 décembre 2026')),\n"
            "  ),\n"
            ")\n"
        ),
        extra_code=(
            "Column(\n"
            "  children: [\n"
            "    const Text('Module'),\n"
            "    Expanded(child: ListView(children: const [Text('11'), Text('12')])),\n"
            "  ],\n"
            ")\n"
        ),
        lines=[
            ("MaterialApp", "Racine thème + navigation."),
            ("Scaffold", "Structure page Material."),
            ("AppBar / body", "Zones standard."),
            ("Expanded + ListView", "Évite overflow vertical."),
        ],
        errors=[
            "ListView dans Column sans hauteur bornée.",
            "Oublier MaterialApp.",
            "Négliger setState et FutureBuilder en révision.",
            "Confondre padding parent et margin.",
        ],
        practices=[
            "Recoder un écran de mémoire chaque jour.",
            "Quiz widgets fondamentaux module 9.",
            "Tester sur petit écran émulateur.",
            "docs.flutter.dev/ui comme index.",
        ],
        question="Quels widgets racines et de layout revois-tu en priorité ?",
        source="https://docs.flutter.dev/ui",
    ),
    "Questions de compréhension": _lesson(
        intro=(
            "L'épreuve teste si tu comprends les mécanismes, pas seulement si tu recopies des exemples. "
            "Entraîne-toi à répondre en quatre temps : définir, illustrer, comparer, prédire un résultat."
        ),
        analogy=(
            "Enseigner à un camarade : si tu peux lui expliquer clairement, tu maîtrises."
        ),
        definition=(
            "Questions de compréhension : items conceptuels (oral/écrit) exigeant explication structurée "
            "avec exemple minimal, pas une liste de mots-clés."
        ),
        definitions=[
            {"term": "Comparer", "definition": "Mettre deux notions en regard (Stateless vs Stateful)."},
            {"term": "Prédire", "definition": "Lire un code court et annoncer la sortie console ou l'UI."},
        ],
        explanation=(
            "Exemples de sujets : final vs const ; async sans await ; push vs pop ; "
            "validator qui retourne null ; jsonDecode vs fromJson. "
            "Réponds en 4-6 phrases + 3 lignes de code. "
            "Utilise le professeur IA en mode interrogation. "
            "Chronomètre 2 minutes par question comme à l'oral."
        ),
        code=(
            "// Question type : que affiche ce programme ?\n"
            "void main() {\n"
            "  final a = const [1, 2];\n"
            "  final b = [...a, 3];\n"
            "  print(b);\n"
            "}\n"
            "// Réponse attendue : [1, 2, 3]\n"
        ),
        extra_code=(
            "// Explique oralement : pourquoi const DateTime.now() est invalide ?\n"
        ),
        lines=[
            ("final vs const", "Sujet comparaison classique."),
            ("[...a, 3]", "Spread copie a et ajoute 3."),
            ("print(b)", "Vérification par exécution."),
            ("4 temps de réponse", "Définir → illustrer → comparer → prédire."),
        ],
        errors=[
            "Réponses d'un mot sans exemple.",
            "Réciter le cours sans adapation à la question.",
            "Ne pas vérifier ses prédictions dans le Code Lab.",
            "Paniquer face à une question inconnue sans stratégie.",
        ],
        practices=[
            "Fiches questions/réponses courtes.",
            "Enregistrement audio 60 s par notion.",
            "Binôme questionneur/répondant.",
            "Relire chaque mauvaise réponse de quiz.",
        ],
        question="Explique StatelessWidget vs StatefulWidget en moins de 6 phrases.",
        source="https://docs.flutter.dev/ui/interactivity",
    ),
    "Exercices de programmation": _lesson(
        intro=(
            "Les exercices notés de la plateforme et du Code Lab transforment la théorie en réflexe. "
            "La veille de l'examen, privilégie des exercices courts mais complets plutôt que "
            "de relire passivement les slides."
        ),
        analogy=(
            "Musculation avec répétitions : la qualité du geste compte plus que la lecture du manuel."
        ),
        definition=(
            "Exercices de programmation : tâches guidées ou autonomes demandant d'écrire, "
            "exécuter et expliquer du Dart/Flutter fonctionnel."
        ),
        definitions=[
            {"term": "Exercice guidé", "definition": "Étapes détaillées dans la leçon."},
            {"term": "Exercice autonome", "definition": "Énoncé ouvert ; tu structures la solution."},
        ],
        explanation=(
            "Cycle recommandé : lire l'énoncé → plan 5 min → coder → exécuter → corriger → "
            "expliquer à voix haute. "
            "Alterne Dart pur (collections, fonctions) et Flutter (widget + setState). "
            "Si bloqué > 10 min, demande un indice au professeur IA, pas la solution complète. "
            "Refais l'exercice le lendemain sans notes."
        ),
        code=(
            "int sum(List<int> values) {\n"
            "  return values.fold(0, (acc, n) => acc + n);\n"
            "}\n\n"
            "void main() {\n"
            "  print(sum([2, 3, 5]));\n"
            "}\n"
        ),
        extra_code=(
            "// Flutter : compteur + bouton + setState en < 30 lignes\n"
        ),
        lines=[
            ("fold(0, (acc, n) => acc + n)", "Agrégation idiomatique."),
            ("sum([2, 3, 5])", "Test => 10."),
            ("Cycle lire → coder → tester", "Méthode d'entraînement."),
            ("Refaire sans notes", "Ancrage mémoire."),
        ],
        errors=[
            "Copier-coller sans exécuter.",
            "Sauter l'explication orale finale.",
            "Ne faire qu'un seul type d'exercice (tout Dart ou tout UI).",
            "Abandonner après une erreur compiler sans lire le message.",
        ],
        practices=[
            "20-30 min d'exos par jour minimum cette semaine.",
            "Noter les erreurs récurrentes dans un carnet.",
            "Varier les énoncés du module 15.",
            "Simuler conditions examen (sans aide) un jour sur deux.",
        ],
        question="Quel cycle d'apprentissage pratique recommandes-tu avant le 14 décembre ?",
        source="https://dart.dev/language",
    ),
    "Analyse de code": _lesson(
        intro=(
            "L'épreuve peut présenter un extrait et demander : que s'affiche ? quelle erreur ? "
            "quel widget manque ? Entraîne-toi à exécuter mentalement ligne par ligne."
        ),
        analogy=(
            "Lire une partition musicale avant de jouer : tu anticipes les notes sans piano."
        ),
        definition=(
            "Analyse de code : lecture structurée d'un programme pour en déduire comportement, "
            "sortie, ou bug sans exécution obligatoire (vérifiée ensuite au Code Lab)."
        ),
        definitions=[
            {"term": "Trace", "definition": "Table des valeurs de variables à chaque étape."},
            {"term": "Effet de bord", "definition": "Modification d'état, I/O, setState."},
        ],
        explanation=(
            "Méthode : (1) identifier point d'entrée main ou build ; (2) lister variables d'état ; "
            "(3) suivre boucles et conditions ; (4) noter appels async (ordre après await). "
            "Pour Flutter : quel widget parent impose contraintes ? "
            "Exercice ci-dessous : prédire 3 puis vérifier."
        ),
        code=(
            "void main() {\n"
            "  var total = 0;\n"
            "  for (var i = 1; i <= 3; i++) {\n"
            "    total += i;\n"
            "  }\n"
            "  print(total);\n"
            "}\n"
            "// Prédiction : 6\n"
        ),
        extra_code=(
            "int x = 5;\n"
            "int f() => x++;\n"
            "void main() => print(f() + f());\n"
            "// Attention aux effets de bord — prédire avant d'exécuter\n"
        ),
        lines=[
            ("for (var i = 1; i <= 3; i++)", "Trois itérations."),
            ("total += i", "1+2+3."),
            ("print(total)", "Sortie console 6."),
            ("Vérifier au Code Lab", "Corrige les intuitions fausses."),
        ],
        errors=[
            "Sauter une itération de boucle mentalement.",
            "Ignorer le type (int vs double).",
            "Oublier que build peut être rappelé plusieurs fois.",
            "Ne pas relire les conditions else.",
        ],
        practices=[
            "Tableau papier colonnes i / total.",
            "Chronomètre 3 min par extrait.",
            "Comparer prédiction et exécution.",
            "Refaire les questions « analyse » des examens blancs.",
        ],
        question="Quelle est la valeur affichée par le programme boucle ci-dessus ?",
        source="https://dart.dev/language/loops",
    ),
    "Correction de programmes": _lesson(
        intro=(
            "Corriger un programme, c'est diagnostiquer (message d'erreur, comportement), "
            "localiser la ligne, appliquer le correctif minimal et retester. "
            "Compétence clé quand le compilateur ou le runtime signale un problème."
        ),
        analogy=(
            "Médecin : symptômes → hypothèse → traitement ciblé, pas remplacement de tout le corps."
        ),
        definition=(
            "Correction de programmes : démarche debug structurée sur erreurs compilation, "
            "runtime ou logique, en reliant au concept théorique (const, null, setState, etc.)."
        ),
        definitions=[
            {"term": "Erreur de compilation", "definition": "Code rejeté avant exécution (types, syntaxe)."},
            {"term": "Erreur runtime", "definition": "Crash ou exception pendant l'exécution."},
        ],
        explanation=(
            "Étapes : lire le message → cliquer sur la ligne → formuler une hypothèse → "
            "une modification → hot restart. "
            "Exemples classiques : const DateTime.now() → final ; variable non initialisée ; "
            "setState après dispose ; cast JSON raté. "
            "Demande d'abord un indice au professeur IA, pas la solution complète, pour apprendre."
        ),
        code=(
            "// Incorrect :\n"
            "// const created = DateTime.now();\n\n"
            "// Corrigé :\n"
            "final created = DateTime.now();\n"
            "print(created);\n"
        ),
        extra_code=(
            "// Oubli setState :\n"
            "// _n++;  // UI ne bouge pas\n"
            "// setState(() => _n++);  // correct\n"
        ),
        lines=[
            ("const DateTime.now()", "Invalide — pas compile-time."),
            ("final created = DateTime.now()", "Correct à l'exécution."),
            ("Lire le message d'erreur", "Première étape debug."),
            ("Correctif minimal", "Une hypothèse à la fois."),
        ],
        errors=[
            "Modifier au hasard jusqu'à compiler.",
            "Ignorer le panneau Problems de l'IDE.",
            "Réécrire tout le fichier.",
            "Ne pas relancer après correction.",
        ],
        practices=[
            "Relier chaque bug à une leçon du cursus.",
            "Carnet « erreurs vues » avant l'examen.",
            "Expliquer la correction à l'oral.",
            "dart analyze en ligne de commande si disponible.",
        ],
        question="Quelles étapes suivre face à une erreur de compilation const ?",
        source="https://dart.dev/language/variables",
    ),
    "Examens blancs chronométrés": _lesson(
        intro=(
            "Les examens blancs de la plateforme simulent durée, enchaînement QCM, code et "
            "questions ouvertes. À J-2 du 14 décembre 2026, passe au moins un blanc Dart et "
            "un blanc Flutter en conditions réelles."
        ),
        analogy=(
            "Répétition générale le théâtre la veille : costume, timing, texte — sans le public final."
        ),
        definition=(
            "Examen blanc chronométré : évaluation complète sous limite de temps, suivie d'analyse "
            "des lacunes et plan de rattrapage ciblé."
        ),
        definitions=[
            {"term": "Seuil 70%", "definition": "Objectif de confort avant l'épreuve réelle."},
            {"term": "Débrief", "definition": "Revue question par question après le chrono."},
        ],
        explanation=(
            "Prépare : téléphone silencieux, notes fermées, minuterie. "
            "Pendant : saute les questions bloquantes, reviens à la fin. "
            "Après : pour chaque erreur, note le module et refais 1 exercice ciblé. "
            "Utilise les examens du menu Examens (Dart + Flutter). "
            "Si < 70%, replanifie 2 h sur les 3 thèmes les plus faibles."
        ),
        code=(
            "// Objectif plateforme :\n"
            "// - Examen blanc Dart : >= 70%\n"
            "// - Examen blanc Flutter : >= 70%\n"
            "// - Temps noté comme jour J\n"
        ),
        extra_code=(
            "// Après le blanc : liste 3 lacunes + 1 action par lacune\n"
        ),
        lines=[
            ("Chrono strict", "Entraînement stress."),
            (">= 70%", "Cible de révision."),
            ("Débrief", "Correction immédiate."),
            ("Plan rattrapage", "Actions concrètes J-1."),
        ],
        errors=[
            "Passer le blanc avec les cours ouverts.",
            "Ne pas corriger après le score.",
            "Abandonner si score bas sans analyse.",
            "Enchaîner plusieurs blancs sans pause.",
        ],
        practices=[
            "Même horaire que l'examen réel si connu.",
            "Noter le temps par section.",
            "Refaire uniquement les questions ratées 48 h après.",
            "Dormir suffisamment la veille du 14.",
        ],
        question="Que faire immédiatement après un examen blanc décevant ?",
        source="https://docs.flutter.dev/reference/sitemap",
    ),
    "Évaluation finale": _lesson(
        intro=(
            "L'évaluation finale du parcours mesure ta maîtrise globale Dart + Flutter : "
            "théorie, lecture de code, petites implémentations et bonnes pratiques. "
            "C'est le dernier signal avant l'épreuve du 14 décembre 2026."
        ),
        analogy=(
            "Bilan de fin d'année scolaire : tu sais ce qui est acquis et ce qui reste fragile."
        ),
        definition=(
            "Évaluation finale : contrôle synthétique couvrant modules 1 à 15, "
            "combinant quiz, exercices, examens et auto-évaluation honnête."
        ),
        definitions=[
            {"term": "Auto-évaluation", "definition": "Checklist compétences cochées honnêtement."},
            {"term": "Prêt pour l'examen", "definition": "Scores blancs OK + explication orale des thèmes clés."},
        ],
        explanation=(
            "Checklist : variables/null safety ; POO ; widgets/layout ; navigation ; Form/setState ; "
            "JSON/HTTP/FutureBuilder ; persistance/architecture de base. "
            "Indicateurs : quiz leçons >= 80%, examens blancs >= 70%, tu expliques 5 notions sans notes. "
            "Si un point est rouge, 1 h de révision ciblée ce soir, pas de nouveau chapitre entier. "
            "Confiance = préparation mesurée, pas intuition."
        ),
        code=(
            "// Checklist orale (exemple) :\n"
            "// [ ] final vs const avec DateTime\n"
            "// [ ] Navigator.push + paramètre typé\n"
            "// [ ] Form + TextFormField validator\n"
            "// [ ] jsonDecode + fromJson\n"
            "// [ ] FutureBuilder 3 états\n"
        ),
        extra_code=(
            "void main() {\n"
            "  print('Évaluation finale — bon courage pour le 14 décembre 2026');\n"
            "}\n"
        ),
        lines=[
            ("Checklist compétences", "Couverture modules 1-15."),
            ("Quiz >= 80%", "Maîtrise par leçon."),
            ("Examens blancs >= 70%", "Niveau épreuve."),
            ("Explication sans notes", "Preuve de compréhension."),
        ],
        errors=[
            "Se fier à un seul bon score ancien.",
            "Négliger Flutter pour ne réviser que Dart.",
            "Réviser une nuit blanche sans sommeil.",
            "Panique au lieu de plan d'action ciblé.",
        ],
        practices=[
            "Synthèse 1 page manuscrite des formules/widgets clés.",
            "Simulation oral 10 min avec professeur IA.",
            "Repos et hydratation veille d'examen.",
            "Arriver tôt le jour J avec pièces d'identité/matériel requis.",
        ],
        question="Quels indicateurs montrent que tu es prêt pour l'examen du 14 décembre 2026 ?",
        source="https://dart.dev/language",
    ),
}