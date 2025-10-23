# 🚀 Plan de Déploiement Complet - CinéMatch

## 📋 Vue d'ensemble

Déploiement professionnel avec:
- ✅ Serveur gratuit (Streamlit Cloud)
- ✅ CI/CD automatique (GitHub Actions)
- ✅ Docker (containerisation)
- ✅ Monitoring & logs
- ✅ Domaine personnalisé (optionnel)

---

## 🎯 Phase 1: Préparation du Code (30 min)

### 1.1 - Structure du Projet
```
movie-recommender-mvp/
├── .github/
│   └── workflows/
│       ├── ci.yml              # Tests automatiques
│       └── deploy.yml          # Déploiement auto
├── .streamlit/
│   ├── config.toml             # Config Streamlit
│   └── secrets.toml            # Secrets (local uniquement)
├── Dockerfile                   # Image Docker
├── docker-compose.yml          # Orchestration
├── .dockerignore               # Fichiers à exclure
├── app.py                      # Application (existant)
├── requirements.txt            # Dépendances (existant)
├── .env                        # Variables locales (existant)
└── runtime.txt                 # Version Python pour déploiement
```

### 1.2 - Fichiers à créer
- [ ] `.streamlit/config.toml` - Configuration Streamlit
- [ ] `.github/workflows/ci.yml` - Tests CI
- [ ] `.github/workflows/deploy.yml` - Déploiement CD
- [ ] `Dockerfile` - Image Docker
- [ ] `docker-compose.yml` - Orchestration
- [ ] `.dockerignore` - Exclusions Docker
- [ ] `runtime.txt` - Version Python
- [ ] `Procfile` - Pour Heroku (alternatif)

### 1.3 - Mise à jour fichiers existants
- [ ] Mettre à jour `.gitignore`
- [ ] Créer `requirements-dev.txt` (outils de dev)
- [ ] Ajouter `pytest` pour tests automatisés

---

## 🌐 Phase 2: Choix du Serveur Gratuit

### Option 1: Streamlit Cloud (Recommandé) ⭐
**Pourquoi:**
- ✅ **100% gratuit** pour projets publics
- ✅ **Déploiement ultra-simple** (3 clics)
- ✅ **CI/CD intégré** avec GitHub
- ✅ **Domaine gratuit**: `votre-app.streamlit.app`
- ✅ **Secrets managés** via interface
- ✅ **Optimisé** pour Streamlit

**Limites:**
- ⚠️ 1 GB RAM (suffisant pour ce projet)
- ⚠️ Apps publiques uniquement (sauf plan payant)

**URL finale:** `https://cinematch.streamlit.app`

### Option 2: Render.com
**Pourquoi:**
- ✅ Gratuit (avec limitations)
- ✅ Support Docker
- ✅ Domaine gratuit
- ⚠️ Plus complexe que Streamlit Cloud

### Option 3: Heroku (Alternative)
**Note:** Heroku n'est plus gratuit depuis Nov 2022
- ❌ Désormais payant ($5/mois minimum)

### Option 4: Docker sur Railway/Fly.io
**Pourquoi:**
- ✅ Support Docker natif
- ✅ Gratuit (avec limitations)
- ⚠️ Configuration plus technique

**💡 Recommandation: Streamlit Cloud + Docker local**

---

## 🐳 Phase 3: Dockerisation (1h)

### 3.1 - Dockerfile Multi-Stage
```dockerfile
# Stage 1: Build
FROM python:3.13-slim as builder
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Stage 2: Production
FROM python:3.13-slim
WORKDIR /app
COPY --from=builder /usr/local/lib/python3.13/site-packages /usr/local/lib/python3.13/site-packages
COPY . .
EXPOSE 8501
CMD ["streamlit", "run", "app.py"]
```

### 3.2 - docker-compose.yml
```yaml
version: '3.8'
services:
  cinematch:
    build: .
    ports:
      - "8501:8501"
    env_file:
      - .env
    volumes:
      - ./data:/app/data
    restart: unless-stopped
```

### 3.3 - Tests Docker
- [ ] Build image: `docker build -t cinematch .`
- [ ] Run container: `docker run -p 8501:8501 cinematch`
- [ ] Tester l'app sur `localhost:8501`

---

## ⚙️ Phase 4: CI/CD avec GitHub Actions (1h)

### 4.1 - Workflow CI (Tests)
```yaml
name: CI - Tests

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - uses: actions/setup-python@v4
        with:
          python-version: '3.13'
      - name: Install dependencies
        run: pip install -r requirements.txt pytest
      - name: Run tests
        run: pytest test_assistant.py
```

### 4.2 - Workflow CD (Déploiement)
```yaml
name: CD - Deploy

on:
  push:
    branches: [main]

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Deploy to Streamlit Cloud
        run: echo "Auto-deployed via Streamlit Cloud"
```

### 4.3 - Workflow Docker Build
```yaml
name: Docker Build

on: [push]

jobs:
  docker:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Build Docker Image
        run: docker build -t cinematch .
      - name: Test Docker Image
        run: docker run -d cinematch
```

---

## 📦 Phase 5: Déploiement sur Streamlit Cloud (30 min)

### 5.1 - Préparation GitHub
- [ ] Créer repo GitHub: `cinematch-app`
- [ ] Push du code:
  ```bash
  git init
  git add .
  git commit -m "Initial commit"
  git remote add origin https://github.com/VOTRE-USERNAME/cinematch-app.git
  git push -u origin main
  ```

### 5.2 - Streamlit Cloud Setup
1. **Aller sur:** https://share.streamlit.io
2. **Se connecter** avec GitHub
3. **New app:**
   - Repository: `VOTRE-USERNAME/cinematch-app`
   - Branch: `main`
   - Main file path: `app.py`
4. **Advanced settings:**
   - Python version: `3.13`
   - Secrets: Ajouter `GROQ_API_KEY` et `TMDB_API_KEY`

### 5.3 - Configuration Secrets
Dans Streamlit Cloud > App settings > Secrets:
```toml
GROQ_API_KEY = "gsk_votre_cle_groq_ici"
TMDB_API_KEY = "votre_cle_tmdb_ici"
```

### 5.4 - Deploy!
- [ ] Cliquer "Deploy"
- [ ] Attendre 2-3 minutes
- [ ] App disponible sur `https://cinematch.streamlit.app`

---

## 🔍 Phase 6: Monitoring & Logs (30 min)

### 6.1 - Streamlit Cloud Logs
- Interface web avec logs en temps réel
- Metrics (CPU, RAM, requêtes)
- Restart automatique en cas d'erreur

### 6.2 - Health Check Endpoint
Ajouter dans `app.py`:
```python
# Health check pour monitoring
if st.query_params.get("health") == "check":
    st.write({"status": "healthy", "version": "2.0"})
    st.stop()
```

### 6.3 - Analytics (optionnel)
- Google Analytics pour tracking visiteurs
- Plausible.io (alternative privacy-friendly)

---

## 🌍 Phase 7: Domaine Personnalisé (Optionnel - 1h)

### 7.1 - Obtenir un domaine gratuit
**Options:**
- Freenom.com (gratuit .tk, .ml, .ga)
- eu.org (gratuit)
- GitHub Pages (sous-domaine)

### 7.2 - Configuration DNS
```
Type: CNAME
Host: cinematch
Value: cinematch.streamlit.app
```

### 7.3 - SSL/TLS
- ✅ Automatique avec Streamlit Cloud
- ✅ Certificat Let's Encrypt gratuit

---

## 📊 Phase 8: Optimisations Production (1h)

### 8.1 - Performance
- [ ] Activer cache Streamlit: `@st.cache_data`, `@st.cache_resource`
- [ ] Compression des images
- [ ] Lazy loading des affiches
- [ ] Minifier le CSS

### 8.2 - Sécurité
- [ ] Vérifier `.gitignore` (pas de secrets)
- [ ] Rate limiting API Groq
- [ ] HTTPS obligatoire (auto avec Streamlit Cloud)
- [ ] Validation inputs utilisateur

### 8.3 - SEO
- [ ] Meta tags dans config.toml
- [ ] Description et favicon
- [ ] Open Graph tags

---

## 🎯 Timeline Estimée

| Phase | Durée | Priorité |
|-------|-------|----------|
| **Phase 1: Préparation** | 30 min | ⭐⭐⭐ Haute |
| **Phase 2: Choix serveur** | 15 min | ⭐⭐⭐ Haute |
| **Phase 3: Docker** | 1h | ⭐⭐ Moyenne |
| **Phase 4: CI/CD** | 1h | ⭐⭐ Moyenne |
| **Phase 5: Déploiement** | 30 min | ⭐⭐⭐ Haute |
| **Phase 6: Monitoring** | 30 min | ⭐⭐ Moyenne |
| **Phase 7: Domaine** | 1h | ⭐ Basse |
| **Phase 8: Optimisations** | 1h | ⭐⭐ Moyenne |
| **TOTAL** | **5-6h** | |

---

## 📋 Checklist de Déploiement

### Avant déploiement:
- [ ] Code testé localement
- [ ] Tests automatisés passent
- [ ] `.env` pas commité
- [ ] `.gitignore` à jour
- [ ] Documentation à jour
- [ ] Secrets séparés du code

### Pendant déploiement:
- [ ] Repo GitHub créé
- [ ] Code pushé
- [ ] Streamlit Cloud configuré
- [ ] Secrets ajoutés
- [ ] Premier déploiement réussi
- [ ] Tests sur URL de prod

### Après déploiement:
- [ ] App accessible publiquement
- [ ] Logs vérifiés
- [ ] Performance acceptable
- [ ] Monitoring actif
- [ ] Documentation déploiement

---

## 🎁 Bonus: Features Avancées

### CI/CD Avancé
- Tests unitaires automatiques
- Tests d'intégration
- Coverage de code
- Linting (Black, Flake8)
- Security scanning

### Infrastructure
- CDN pour assets (Cloudflare)
- Database (PostgreSQL sur Render)
- Redis pour cache
- Load balancing

### Monitoring Avancé
- Sentry pour error tracking
- Prometheus + Grafana
- Uptime monitoring (UptimeRobot)

---

## 💰 Coûts Estimés

### Configuration Recommandée (100% Gratuit)
- **Streamlit Cloud:** $0/mois (plan gratuit)
- **GitHub:** $0/mois (repo public)
- **GitHub Actions:** $0/mois (2000 min gratuits)
- **Domain .tk:** $0/mois (Freenom)
- **SSL:** $0/mois (Let's Encrypt)
- **Monitoring:** $0/mois (Streamlit Cloud inclus)

**TOTAL: $0/mois** 🎉

### Configuration Premium (optionnel)
- **Streamlit Cloud Pro:** $20/mois (apps privées, plus de ressources)
- **Domain .com:** $10-15/an
- **Sentry Pro:** $26/mois
- **CDN Cloudflare:** $0-20/mois

---

## 🚀 Recommandation Finale

### Plan Minimum Viable (2h):
1. ✅ Créer repo GitHub
2. ✅ Déployer sur Streamlit Cloud
3. ✅ Configurer secrets
4. ✅ Vérifier logs

### Plan Complet (6h):
1. ✅ Minimum Viable
2. ✅ Dockerisation
3. ✅ CI/CD GitHub Actions
4. ✅ Monitoring
5. ✅ Domaine personnalisé
6. ✅ Optimisations

### Plan Pro (12h+):
1. ✅ Plan Complet
2. ✅ Tests unitaires complets
3. ✅ Database PostgreSQL
4. ✅ Cache Redis
5. ✅ Analytics avancé
6. ✅ Error tracking (Sentry)

---

## ❓ Questions Avant de Commencer

**Pour vous aider à décider, répondez:**

1. **Urgence du déploiement?**
   - Rapide (2h) → Streamlit Cloud direct
   - Normal (6h) → Plan complet
   - Pas pressé (12h+) → Plan pro

2. **Besoin de Docker?**
   - Oui → Pour dev local et potentiel migration
   - Non → Streamlit Cloud suffit

3. **Repo public ou privé?**
   - Public → Streamlit Cloud gratuit
   - Privé → Streamlit Cloud Pro ($20/mois)

4. **Domaine personnalisé nécessaire?**
   - Oui → Ajouter Phase 7
   - Non → `cinematch.streamlit.app` suffit

5. **Monitoring avancé nécessaire?**
   - Oui → Sentry, Prometheus
   - Non → Streamlit Cloud logs suffisent

---

## 📝 Prochaines Étapes

**Si vous validez ce plan, je vais:**

1. ✅ Créer tous les fichiers de configuration
2. ✅ Dockeriser l'application
3. ✅ Setup CI/CD GitHub Actions
4. ✅ Guide pas-à-pas pour déploiement Streamlit Cloud
5. ✅ Scripts d'automatisation
6. ✅ Documentation complète déploiement

**Temps estimé:** 1-2 heures pour tout préparer

**Votre décision:**
- **Option A:** Plan Minimum (2h) - Déploiement rapide Streamlit Cloud
- **Option B:** Plan Complet (6h) - Tout sauf features pro
- **Option C:** Plan Pro (12h+) - Configuration entreprise complète

**Quelle option choisissez-vous?** 🎯
