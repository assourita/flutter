# Flutter Learning Studio

Plateforme personnelle d'apprentissage Dart & Flutter assistée par un professeur IA.

**Objectif prioritaire :** préparation à l'examen Flutter du **14 décembre 2026**.

## Stack

- Frontend : React, TypeScript, Vite, Tailwind CSS, React Router, TanStack Query, Monaco Editor
- Backend : Django, Django REST Framework, SimpleJWT
- Base : SQLite par défaut (PostgreSQL configurable)
- IA : API LLM configurable + professeur local de secours
- Code Lab : exécution Dart via CLI locale isolée (`subprocess`)

## Démarrage rapide

### 1. Backend

```bash
cd backend
py -m pip install -r requirements.txt
py manage.py migrate
py manage.py seed_curriculum
py manage.py runserver
```

Compte démo :

- Identifiant : `apprenant`
- Mot de passe : `apprendre2026`

### 2. Frontend

```bash
cd frontend
npm install
npm run dev
```

Ouvre `http://localhost:5173`.

### 3. Clé IA (optionnel)

Ajoute ta clé dans `.env` (local uniquement, jamais commitée) :

```env
AI_API_KEY=xai-...
```

Sans clé, le professeur local pédagogique reste disponible.

### 4. Déploiement Render

Voir le guide : [`docs/RENDER.md`](docs/RENDER.md)  
Blueprint prêt : [`render.yaml`](render.yaml)

## Structure

```text
frontend/   Application React
backend/    API Django
content/    Contenus pédagogiques additionnels
docs/       Documentation
```

## Phases

- **Phase B (faite)** : architecture, apps, modèles, routes, écrans de base, seed curriculum
- **Phase C** : design system enrichi et polish UX
- **Phase D+** : auth avancée, leçons détaillées, IA profonde, Code Lab, évaluations

## Notes

- L'aperçu Flutter UI n'est pas inclus en Phase 1.
- Docker n'est pas obligatoire.
- Les statistiques affichées viennent des données réellement enregistrées.
