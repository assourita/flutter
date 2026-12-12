# Architecture — Flutter Learning Studio

## Vue d'ensemble

```text
React (Vite)  →  Django REST API  →  PostgreSQL/SQLite
                      ↓
                 AI Teacher Service → LLM API (optionnel)
                      ↓
                 Code Execution Service → dart CLI isolé
```

## Apps backend

| App | Rôle |
|-----|------|
| accounts | Authentification / profil |
| courses | Course + Module |
| lessons | Leçons structurées |
| progress | Progression et statistiques |
| ai_teacher | Conversations et service pédagogique |
| exercises | Exercices et tentatives |
| quizzes | Quiz et scoring |
| exams | Examens blancs |
| code_execution | Snippets + runs Dart |
| analytics | Agrégats de performance |

## Décisions Phase 1

- Contenu de référence seedé, enrichi par l'IA
- Professeur progressif (attend les réponses)
- Éditeur dans les leçons (via Code Lab) + Code Lab indépendant
- SQLite par défaut pour démarrer vite ; Postgres via `DB_ENGINE=postgres`
