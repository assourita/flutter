# Déployer Flutter Learning Studio sur Render

## Prérequis

- Compte [Render](https://dashboard.render.com)
- Repo GitHub poussé (`assourita/flutter`)
- Clé xAI Grok (à coller **uniquement** dans Render, jamais dans Git)

## 1. Déconnecter Grok en local (fait)

Dans `.env` local, `AI_API_KEY` est vide → le professeur de secours fonctionne sans Grok.

**Important :** si ta clé a déjà circulé (chat, commit, capture d’écran), régénère-la sur [console.x.ai](https://console.x.ai).

## 2. Déployer avec le Blueprint

1. Ouvre [Render Dashboard](https://dashboard.render.com) → **New** → **Blueprint**
2. Connecte le repo `assourita/flutter`
3. Render lit `render.yaml` et propose :
   - `fls-db` (PostgreSQL free)
   - `fls-api` (Django / Gunicorn free)
   - `fls-web` (Static Site — gratuit, sans `plan` dans le YAML)
4. Avant **Apply**, renseigne les variables marquées *sync: false* (voir ci-dessous), ou crée d’abord puis édite-les

> Si tu vois `no such plan free for service type web` sur le front : le Static Site ne doit **pas** avoir `plan: free` (déjà corrigé dans `render.yaml`).

## 3. Variables à renseigner à la main

### Backend `fls-api`

| Variable | Valeur |
|---|---|
| `AI_API_KEY` | ta clé Grok (`xai-...`) |
| `CORS_ALLOWED_ORIGINS` | `https://fls-web.onrender.com` *(remplace par l’URL réelle du front)* |
| `CSRF_TRUSTED_ORIGINS` | même URL `https://...` |

Les autres (`DATABASE_URL`, `DJANGO_SECRET_KEY`, modèle Grok…) sont déjà prévues.

### Frontend `fls-web`

| Variable | Valeur |
|---|---|
| `VITE_API_URL` | `https://fls-api.onrender.com/api` *(URL réelle du backend + `/api`)* |

> `VITE_*` est injecté **au build**. Après chaque changement de `VITE_API_URL`, reclique **Clear build cache & deploy** sur le Static Site.

## 4. Ordre recommandé

1. Déploie le Blueprint (DB + API + Web)
2. Attends que `fls-api` soit **Live** (migrate + seed dans le build)
3. Note les URLs exactes Render
4. Mets `CORS_ALLOWED_ORIGINS`, `CSRF_TRUSTED_ORIGINS`, `AI_API_KEY` sur l’API → **Manual Deploy**
5. Mets `VITE_API_URL` sur le front → **Clear build cache & deploy**
6. Ouvre le front → login `apprenant` / `apprendre2026`

## 5. Déploiement manuel (sans Blueprint)

### PostgreSQL

New → PostgreSQL → copie l’**Internal Database URL**.

### Web Service API

- Root Directory : `backend`
- Build :
  ```bash
  pip install -r requirements.txt && python manage.py collectstatic --noinput && python manage.py migrate && python manage.py seed_curriculum
  ```
- Start :
  ```bash
  gunicorn config.wsgi:application --bind 0.0.0.0:$PORT
  ```
- Env : comme le tableau ci-dessus + `DATABASE_URL` + `DJANGO_DEBUG=False`

### Static Site front

- Root Directory : `frontend`
- Build : `npm install && npm run build`
- Publish : `dist`
- Rewrite : `/*` → `/index.html`
- Env : `VITE_API_URL=https://TON-API.onrender.com/api`

## 6. Vérifications

- `https://TON-API.onrender.com/api/auth/login/` répond (POST JSON)
- Front charge les modules / leçons
- Professeur IA : avec `AI_API_KEY` → Grok ; sans clé → mode local

## 7. Limites free Render

- L’API s’endort après inactivité (~15 min) → 1er appel lent
- Le Code Lab (`dart run`) nécessite Dart installé sur le serveur : **non garanti** sur le plan free ; l’IA + cours + quiz/examens fonctionnent
- Ne committe jamais `.env` ni `AI_API_KEY`
