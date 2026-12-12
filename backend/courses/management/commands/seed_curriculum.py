from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand

from courses.assessments_data import EXAMS, EXERCISES, EXTRA_QUIZZES
from courses.lesson_catalog import get_lesson_content
from courses.models import Course, Module
from exams.models import Exam
from exercises.models import Exercise
from lessons.models import Lesson
from quizzes.models import Question, Quiz

MODULES = [
    {
        "order": 1,
        "title": "Introduction à la programmation",
        "description": "Comprendre la programmation, Dart et Flutter.",
        "lessons": [
            "Qu'est-ce que la programmation ?",
            "Qu'est-ce qu'un langage de programmation ?",
            "Présentation de Dart",
            "Présentation de Flutter",
            "Différence entre Dart et Flutter",
            "Installation et environnement de développement",
            "Structure d'un programme Dart",
            "Première exécution",
        ],
    },
    {
        "order": 2,
        "title": "Variables et types de données",
        "description": "Maîtriser les variables, types et opérateurs Dart.",
        "lessons": [
            "Déclaration des variables",
            "String",
            "int",
            "double",
            "bool",
            "var",
            "final et const",
            "Interpolation de chaînes",
            "Conversion de types",
            "Opérateurs arithmétiques",
            "Opérateurs de comparaison",
            "Opérateurs logiques",
        ],
    },
    {
        "order": 3,
        "title": "Conditions et structures de contrôle",
        "description": "if, switch, boucles et contrôle de flux.",
        "lessons": [
            "if",
            "else",
            "else if",
            "switch",
            "Opérateur ternaire",
            "Boucle for",
            "Boucle while",
            "Boucle do while",
            "break et continue",
        ],
    },
    {
        "order": 4,
        "title": "Fonctions",
        "description": "Déclarer, paramétrer et réutiliser des fonctions.",
        "lessons": [
            "Déclaration d'une fonction",
            "Paramètres",
            "Arguments",
            "Valeurs de retour",
            "Fonctions void",
            "Paramètres optionnels",
            "Paramètres nommés",
            "Fonctions fléchées",
            "Portée des variables",
        ],
    },
    {
        "order": 5,
        "title": "Collections",
        "description": "List, Set, Map et manipulations courantes.",
        "lessons": [
            "List",
            "Set",
            "Map",
            "Ajout et suppression d'éléments",
            "Parcours des collections",
            "Méthodes courantes",
            "Manipulation de données",
        ],
    },
    {
        "order": 6,
        "title": "Programmation orientée objet",
        "description": "Classes, héritage, polymorphisme et mixins.",
        "lessons": [
            "Classes et objets",
            "Attributs et propriétés",
            "Méthodes",
            "Constructeurs",
            "Constructeurs nommés",
            "Encapsulation",
            "Getters et setters",
            "Héritage",
            "extends",
            "super",
            "Polymorphisme",
            "Classes abstraites",
            "Interfaces",
            "Mixins",
        ],
    },
    {
        "order": 7,
        "title": "Concepts avancés de Dart",
        "description": "Null safety, exceptions, Futures et Streams.",
        "lessons": [
            "Null safety",
            "Types nullable",
            "Opérateur ?.",
            "Opérateur !",
            "Opérateur ??",
            "Exceptions",
            "try/catch/finally",
            "Futures",
            "async et await",
            "Streams",
            "Gestion des erreurs",
        ],
    },
    {
        "order": 8,
        "title": "Découverte de Flutter",
        "description": "Architecture Flutter et premier projet.",
        "lessons": [
            "Architecture Flutter",
            "Fonctionnement de Flutter",
            "Relation entre Dart et Flutter",
            "Création d'un projet",
            "Structure des dossiers",
            "Point d'entrée main()",
            "Fonction runApp()",
            "MaterialApp",
            "Scaffold",
            "BuildContext",
            "Arbre des widgets",
        ],
    },
    {
        "order": 9,
        "title": "Widgets fondamentaux",
        "description": "Les widgets essentiels pour construire une UI.",
        "lessons": [
            "Text",
            "Container",
            "Row",
            "Column",
            "Stack",
            "Center",
            "Padding",
            "SizedBox",
            "Image",
            "Icon",
            "ElevatedButton",
            "TextButton",
            "FloatingActionButton",
            "ListView",
            "GridView",
            "Card",
            "AppBar",
        ],
    },
    {
        "order": 10,
        "title": "Mise en page et design",
        "description": "Alignements, contraintes et décorations.",
        "lessons": [
            "Alignement",
            "Espacement",
            "Dimensions",
            "Marges",
            "Padding",
            "Contraintes",
            "Expanded",
            "Flexible",
            "MainAxisAlignment",
            "CrossAxisAlignment",
            "BoxDecoration",
            "Bordures",
            "Couleurs",
            "Images et icônes",
        ],
    },
    {
        "order": 11,
        "title": "Interactions et navigation",
        "description": "Événements, routes et navigation entre écrans.",
        "lessons": [
            "Gestion des événements",
            "onPressed",
            "Navigation entre écrans",
            "Navigator.push",
            "Navigator.pop",
            "Routes",
            "Passage de paramètres",
            "Navigation structurée",
        ],
    },
    {
        "order": 12,
        "title": "Formulaires et gestion des états",
        "description": "Forms, validation et StatefulWidget.",
        "lessons": [
            "TextField",
            "TextEditingController",
            "Form",
            "TextFormField",
            "Validation",
            "StatefulWidget",
            "StatelessWidget",
            "setState()",
            "Cycle de vie des widgets",
        ],
    },
    {
        "order": 13,
        "title": "Données et communication",
        "description": "JSON, HTTP et FutureBuilder.",
        "lessons": [
            "JSON",
            "Sérialisation",
            "Désérialisation",
            "Requêtes HTTP",
            "API REST",
            "FutureBuilder",
            "Chargement des données",
            "Gestion des erreurs réseau",
        ],
    },
    {
        "order": 14,
        "title": "Persistance et architecture",
        "description": "Stockage local et organisation du code.",
        "lessons": [
            "Stockage local",
            "SharedPreferences",
            "SQLite",
            "Organisation du code",
            "Séparation des responsabilités",
            "Introduction à Provider",
            "Introduction à Riverpod",
            "Bonnes pratiques",
        ],
    },
    {
        "order": 15,
        "title": "Révisions et préparation à l'examen",
        "description": "Révisions ciblées et examens blancs.",
        "lessons": [
            "Révision générale de Dart",
            "Révision de la POO",
            "Révision de Flutter",
            "Questions de compréhension",
            "Exercices de programmation",
            "Analyse de code",
            "Correction de programmes",
            "Examens blancs chronométrés",
            "Évaluation finale",
        ],
    },
]


def _normalize_question_type(qtype):
    if qtype in Question.QuestionType.values:
        return qtype
    mapping = {
        "mcq": Question.QuestionType.MCQ,
        "true_false": Question.QuestionType.TRUE_FALSE,
        "short": Question.QuestionType.SHORT,
        "predict": Question.QuestionType.PREDICT,
        "find_error": Question.QuestionType.FIND_ERROR,
        "code_analysis": Question.QuestionType.CODE_ANALYSIS,
        "comprehension": Question.QuestionType.COMPREHENSION,
    }
    return mapping.get(qtype, Question.QuestionType.MCQ)


def _seed_quiz_questions(quiz, questions):
    """Remplace les questions d'un quiz pour appliquer les enrichissements."""
    quiz.questions.all().delete()
    for q_index, question in enumerate(questions, start=1):
        Question.objects.create(
            quiz=quiz,
            statement=question["statement"],
            question_type=_normalize_question_type(question["question_type"]),
            options=question["options"],
            correct_answer=question["correct_answer"],
            explanation=question.get("explanation", ""),
            order=q_index,
            points=question.get("points", 1),
        )


class Command(BaseCommand):
    help = "Seed the Flutter Learning Studio curriculum and demo learner."

    def handle(self, *args, **options):
        User = get_user_model()
        user, created = User.objects.get_or_create(
            username="apprenant",
            defaults={
                "email": "apprenant@flutterstudio.local",
                "first_name": "Maycelline",
                "last_name": "Lie",
            },
        )
        if created:
            user.set_password("apprendre2026")
            user.save()
            self.stdout.write(self.style.SUCCESS("Utilisateur apprenant créé (apprenant / apprendre2026)"))
        else:
            self.stdout.write("Utilisateur apprenant déjà présent")

        course, _ = Course.objects.get_or_create(
            title="Flutter Learning Studio — Parcours complet",
            defaults={
                "description": (
                    "Parcours personnel Dart & Flutter pour réussir l'examen du 14 décembre 2026."
                ),
                "level": Course.Level.BEGINNER,
                "status": Course.Status.PUBLISHED,
            },
        )

        total_lessons = 0
        for module_data in MODULES:
            module, _ = Module.objects.update_or_create(
                course=course,
                order=module_data["order"],
                defaults={
                    "title": module_data["title"],
                    "description": module_data["description"],
                    "estimated_duration_minutes": max(30, len(module_data["lessons"]) * 15),
                    "level": Course.Level.BEGINNER
                    if module_data["order"] <= 7
                    else Course.Level.INTERMEDIATE,
                },
            )
            for index, lesson_title in enumerate(module_data["lessons"], start=1):
                lesson, _ = Lesson.objects.update_or_create(
                    module=module,
                    order=index,
                    defaults={
                        "title": lesson_title,
                        "summary": f"Leçon sur {lesson_title}.",
                        "objectives": [
                            f"Comprendre {lesson_title}",
                            "Savoir l'appliquer dans un exemple",
                            "Éviter les erreurs fréquentes",
                        ],
                        "prerequisites": ["Avoir suivi les leçons précédentes du module"]
                        if index > 1
                        else ["Aucun prérequis"],
                        "content": get_lesson_content(
                            module_data["order"],
                            lesson_title,
                            module.title,
                        ),
                        "estimated_duration_minutes": 20,
                        "difficulty": Lesson.Difficulty.BEGINNER
                        if module_data["order"] <= 7
                        else Lesson.Difficulty.INTERMEDIATE,
                        "is_published": True,
                        "requires_validation": index == len(module_data["lessons"]),
                    },
                )
                total_lessons += 1

        # Remplace les anciens quiz courts (souvent 1 question) par la banque enrichie.
        Quiz.objects.filter(lesson__module__course=course).delete()

        exercises_count = 0
        for item in EXERCISES:
            lesson = Lesson.objects.filter(
                module__course=course,
                module__order=item["module_order"],
                title=item["lesson_title"],
            ).first()
            if not lesson:
                continue
            _, created_ex = Exercise.objects.update_or_create(
                lesson=lesson,
                title=item["title"],
                defaults={
                    "statement": item["statement"],
                    "objective": item.get("objective", ""),
                    "instructions": item.get("instructions", ""),
                    "example": item.get("example", ""),
                    "constraints": item.get("constraints", ""),
                    "starter_code": item.get("starter_code", ""),
                    "difficulty": item.get("difficulty", Exercise.Difficulty.BEGINNER),
                    "exercise_type": item.get("exercise_type", Exercise.ExerciseType.WRITE_FUNCTION),
                    "expected_behavior": item.get("expected_behavior", ""),
                    "correction": item.get("correction", ""),
                    "test_cases": item.get("test_cases", []),
                    "hints": item.get("hints", []),
                    "order": item.get("order", 1),
                    "is_guided": item.get("is_guided", False),
                },
            )
            exercises_count += 1

        quizzes_extra = 0
        for item in EXTRA_QUIZZES:
            lesson = Lesson.objects.filter(
                module__course=course,
                module__order=item["module_order"],
                title=item["lesson_title"],
            ).first()
            if not lesson:
                continue
            quiz, _ = Quiz.objects.update_or_create(
                lesson=lesson,
                title=item["title"],
                defaults={
                    "description": item.get("description", ""),
                    "duration_minutes": item.get("duration_minutes", 12),
                    "passing_score": 70,
                },
            )
            _seed_quiz_questions(quiz, item["questions"])
            quizzes_extra += 1

        exams_count = 0
        for item in EXAMS:
            Exam.objects.update_or_create(
                title=item["title"],
                defaults={
                    "description": item["description"],
                    "duration_minutes": item["duration_minutes"],
                    "total_score": item["total_score"],
                    "skills": item["skills"],
                    "questions": item["questions"],
                    "is_published": True,
                },
            )
            exams_count += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Curriculum prêt : {course.modules.count()} modules, {total_lessons} leçons, "
                f"{exercises_count} exercices, {quizzes_extra} quiz extra, {exams_count} examens."
            )
        )

