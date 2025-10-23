# 🚀 Guide de Déploiement Complet - CinéMatch

Ce guide vous accompagne pas-à-pas pour déployer votre application CinéMatch en production.

---

## 📋 Table des Matières

1. [Prérequis](#-prérequis)
2. [Test Local avec Docker](#-test-local-avec-docker)
3. [Configuration GitHub](#-configuration-github)
4. [Déploiement Streamlit Cloud](#-déploiement-streamlit-cloud)
5. [Vérification CI/CD](#-vérification-cicd)
6. [Dépannage](#-dépannage)
7. [Commandes Utiles](#-commandes-utiles)

---

## ✅ Prérequis

### Logiciels Nécessaires
- [ ] **Docker Desktop** installé et fonctionnel
  - Windows/Mac: [Docker Desktop](https://www.docker.com/products/docker-desktop/)
  - Linux: `sudo apt-get install docker.io docker-compose`
- [ ] **Git** installé
- [ ] **Compte GitHub** (gratuit)
- [ ] **Compte Streamlit Cloud** (gratuit, via GitHub)

### Fichiers Requis
- [ ] `movies.csv` (dataset MovieLens)
- [ ] `links.csv` (dataset MovieLens)
- [ ] Fichier `.env` avec vos clés API

### Vérification Installation

```bash
# Vérifier Docker
docker --version
docker-compose --version

# Vérifier Git
git --version
```

---

## 🐳 Test Local avec Docker

### Étape 1: Build de l'Image Docker

```bash
# Aller dans le dossier du projet
cd d:\MesProjetsPersonnels\python-projects\systems-recommender\movie-recommender-mvp

# Build l'image (première fois: 2-3 minutes)
docker build -t cinematch:latest .
```

**Résultat attendu:**
```
[+] Building 45.3s (15/15) FINISHED
 => => naming to docker.io/library/cinematch:latest
```

### Étape 2: Tester avec Docker Compose

```bash
# Lancer l'application
docker-compose up

# Ou en mode détaché (arrière-plan)
docker-compose up -d
```

**Résultat attendu:**
```
cinematch-app  | You can now view your Streamlit app in your browser.
cinematch-app  | Network URL: http://0.0.0.0:8501
cinematch-app  | External URL: http://192.168.x.x:8501
```

### Étape 3: Vérifier le Fonctionnement

1. **Ouvrir le navigateur:** http://localhost:8501
2. **Tester les recommandations:**
   - Sélectionner un film
   - Cliquer "🎯 Obtenir des recommandations"
   - Vérifier que les affiches s'affichent
3. **Tester l'assistant:**
   - Poser une question: "Comment fonctionne ce système?"
   - Vérifier la réponse instantanée

### Étape 4: Arrêter Docker

```bash
# Arrêter et supprimer les conteneurs
docker-compose down

# Voir les logs en cas d'erreur
docker-compose logs
```

---

## 🔧 Configuration GitHub

### Étape 1: Créer un Repository GitHub

1. **Aller sur:** https://github.com/new
2. **Nom du repository:** `cinematch-recommender` (ou votre choix)
3. **Visibilité:** Public ou Private (selon votre préférence)
4. **NE PAS** cocher "Initialize with README" (déjà présent)
5. **Cliquer:** "Create repository"

### Étape 2: Initialiser Git Localement

```bash
# Dans le dossier du projet
cd d:\MesProjetsPersonnels\python-projects\systems-recommender\movie-recommender-mvp

# Initialiser Git (si pas déjà fait)
git init

# Ajouter tous les fichiers (sauf ceux dans .gitignore)
git add .

# Premier commit
git commit -m "Initial commit - CinéMatch MVP with Docker & CI/CD"

# Ajouter le remote (remplacer YOUR_USERNAME)
git remote add origin https://github.com/YOUR_USERNAME/cinematch-recommender.git

# Pousser vers GitHub
git branch -M main
git push -u origin main
```

### Étape 3: Vérifier GitHub Actions

1. **Aller sur votre repository GitHub**
2. **Cliquer:** Onglet "Actions"
3. **Vérifier:** Workflows "CI - Tests" et "Docker Build & Push" sont listés
4. **Premier push:** Les workflows se lancent automatiquement

**Résultat attendu:**
- ✅ CI - Tests: Success (tests passent)
- ✅ Docker Build & Push: Success (image construite)

### Étape 4: Configurer Secrets (Optionnel pour Docker Push)

Si vous voulez pusher l'image Docker vers GitHub Container Registry:

1. **GitHub > Settings > Secrets and variables > Actions**
2. **Ajouter:** `GROQ_API_KEY` et `TMDB_API_KEY` (optionnel)
3. Les workflows utilisent automatiquement `GITHUB_TOKEN`

---

## ☁️ Déploiement Streamlit Cloud

### Étape 1: Créer un Compte Streamlit Cloud

1. **Aller sur:** https://share.streamlit.io/
2. **Cliquer:** "Sign in with GitHub"
3. **Autoriser:** Streamlit à accéder à vos repositories

### Étape 2: Déployer l'Application

1. **Cliquer:** "New app" (bouton en haut à droite)
2. **Remplir le formulaire:**
   - **Repository:** Sélectionner votre repo `cinematch-recommender`
   - **Branch:** `main`
   - **Main file path:** `app.py`
   - **App URL (optionnel):** Personnaliser l'URL (ex: `cinematch-yourname`)
3. **Cliquer:** "Deploy!"

**Temps de déploiement:** 3-5 minutes

### Étape 3: Configurer les Secrets

**IMPORTANT:** Streamlit Cloud a besoin de vos clés API!

1. **Pendant le déploiement, cliquer:** "Advanced settings"
2. **Ou après déploiement:** App menu (⋮) > Settings > Secrets
3. **Copier-coller** le contenu de `.streamlit/secrets.toml`:

```toml
GROQ_API_KEY = "gsk_votre_cle_groq_ici"
TMDB_API_KEY = "votre_cle_tmdb_ici"
```

4. **Cliquer:** "Save"
5. **L'app redémarre automatiquement**

### Étape 4: Upload des Datasets

**Streamlit Cloud détecte automatiquement les CSV dans le repo!**

Vérifiez que ces fichiers sont bien dans votre repository GitHub:
- ✅ `movies.csv`
- ✅ `links.csv`

**Note:** Si les fichiers sont trop gros (>25MB), utilisez Git LFS:

```bash
# Installer Git LFS
git lfs install

# Tracker les CSV
git lfs track "*.csv"

# Commit et push
git add .gitattributes *.csv
git commit -m "Add datasets with Git LFS"
git push
```

### Étape 5: Vérifier le Déploiement

1. **URL de votre app:** `https://yourapp.streamlit.app`
2. **Tester:**
   - ✅ Page se charge sans erreur
   - ✅ Films apparaissent dans le dropdown
   - ✅ Recommandations fonctionnent
   - ✅ Affiches TMDb s'affichent
   - ✅ Assistant Groq répond instantanément

### Étape 6: Configurer le Domaine (Optionnel)

1. **Streamlit App menu (⋮) > Settings > General**
2. **Custom subdomain:** Changer `yourapp` en ce que vous voulez
3. **Sauvegarder**

---

## 🔍 Vérification CI/CD

### Workflow CI - Tests

**Déclenché par:**
- Push sur `main` ou `develop`
- Pull Request vers `main`

**Vérifie:**
1. Installation des dépendances
2. Exécution de `test_assistant.py`
3. Couverture de code

**Comment voir les résultats:**
1. GitHub > Repository > Actions
2. Cliquer sur le workflow "CI - Tests"
3. Voir les logs détaillés

### Workflow Docker Build & Push

**Déclenché par:**
- Push sur `main`
- Création de tag (ex: `v1.0.0`)

**Actions:**
1. Build de l'image Docker multi-plateforme
2. Push vers GitHub Container Registry (ghcr.io)
3. Tag automatique (latest, version)

**Comment utiliser l'image:**

```bash
# Pull l'image depuis GitHub Container Registry
docker pull ghcr.io/YOUR_USERNAME/cinematch-recommender:latest

# Run l'image
docker run -p 8501:8501 \
  -e GROQ_API_KEY=your_key \
  -e TMDB_API_KEY=your_key \
  ghcr.io/YOUR_USERNAME/cinematch-recommender:latest
```

---

## 🛠️ Dépannage

### Problème 1: Docker Build Échoue

**Erreur:**
```
ERROR [internal] load metadata for docker.io/library/python:3.13-slim
```

**Solutions:**
1. Vérifier que Docker Desktop est lancé
2. Vérifier la connexion Internet
3. Retry: `docker build --no-cache -t cinematch:latest .`

### Problème 2: Application Streamlit Cloud ne Démarre Pas

**Erreur:** "Error: ModuleNotFoundError"

**Solutions:**
1. Vérifier `requirements.txt` contient tous les packages
2. Vérifier `runtime.txt` spécifie Python 3.13.0
3. Voir les logs: App menu (⋮) > Manage app > Logs

### Problème 3: Assistant ne Répond Pas en Production

**Erreur:** "API key missing"

**Solutions:**
1. Vérifier les secrets Streamlit Cloud:
   - App menu (⋮) > Settings > Secrets
   - Format correct: `GROQ_API_KEY = "gsk_..."`
2. Redémarrer l'app: App menu (⋮) > Reboot app

### Problème 4: Affiches ne S'affichent Pas

**Cause possible:** Clé TMDb invalide ou expirée

**Solutions:**
1. Tester la clé: https://www.themoviedb.org/settings/api
2. Générer nouvelle clé si besoin
3. Mettre à jour secrets Streamlit Cloud

### Problème 5: Dataset Trop Gros pour GitHub

**Erreur:** "File exceeds GitHub's file size limit of 100 MB"

**Solution:** Utiliser Git LFS (voir Étape 4 Streamlit Cloud)

### Problème 6: GitHub Actions Échoue

**Erreur:** "Process completed with exit code 1"

**Solutions:**
1. Cliquer sur le workflow rouge pour voir les logs
2. Vérifier que `test_assistant.py` passe localement:
   ```bash
   python test_assistant.py
   ```
3. Si tests échouent, corriger et push

---

## 📖 Commandes Utiles

### Docker Commands

```bash
# Build l'image
docker build -t cinematch:latest .

# Run le container
docker run -p 8501:8501 --env-file .env cinematch:latest

# Avec Docker Compose
docker-compose up          # Lancer
docker-compose up -d       # Lancer en arrière-plan
docker-compose down        # Arrêter
docker-compose logs        # Voir les logs
docker-compose logs -f     # Voir les logs en temps réel

# Lister les containers
docker ps

# Arrêter un container
docker stop cinematch-app

# Supprimer un container
docker rm cinematch-app

# Supprimer une image
docker rmi cinematch:latest

# Nettoyer tout
docker system prune -a
```

### Git Commands

```bash
# Status des fichiers
git status

# Ajouter des modifications
git add .

# Commit
git commit -m "Update: description"

# Push vers GitHub
git push origin main

# Pull depuis GitHub
git pull origin main

# Voir l'historique
git log --oneline

# Créer une branche
git checkout -b feature/new-feature

# Merger une branche
git checkout main
git merge feature/new-feature
```

### Streamlit Commands

```bash
# Lancer l'app localement
streamlit run app.py

# Lancer avec port spécifique
streamlit run app.py --server.port 8502

# Lancer avec thème sombre
streamlit run app.py --theme.base dark

# Nettoyer le cache
streamlit cache clear
```

### Python Commands

```bash
# Activer l'environnement virtuel
# Windows:
.\venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Installer dépendances
pip install -r requirements.txt

# Mettre à jour un package
pip install --upgrade streamlit

# Freeze les dépendances
pip freeze > requirements.txt

# Run les tests
python test_assistant.py

# Run les tests avec pytest
pytest test_assistant.py -v
```

---

## 🎯 Checklist Finale de Déploiement

### Avant de Déployer
- [ ] Tests locaux passent (app fonctionne)
- [ ] Docker build réussit
- [ ] Docker Compose run fonctionne
- [ ] `.gitignore` configuré (secrets exclus)
- [ ] `requirements.txt` à jour
- [ ] Datasets (`movies.csv`, `links.csv`) présents

### GitHub
- [ ] Repository créé
- [ ] Code pushé
- [ ] Workflows GitHub Actions réussissent (✅ verts)
- [ ] Secrets configurés (si nécessaire)

### Streamlit Cloud
- [ ] App déployée avec succès
- [ ] Secrets configurés (GROQ_API_KEY, TMDB_API_KEY)
- [ ] Datasets chargés
- [ ] Tests fonctionnels:
  - [ ] Recommandations fonctionnent
  - [ ] Affiches s'affichent
  - [ ] Assistant répond
  - [ ] Interface responsive
- [ ] URL personnalisée configurée (optionnel)

### Post-Déploiement
- [ ] Partager l'URL avec les utilisateurs
- [ ] Monitorer les logs Streamlit Cloud
- [ ] Vérifier les quotas API (Groq, TMDb)
- [ ] Créer un README.md avec l'URL de l'app

---

## 📊 Architecture de Déploiement

```
┌─────────────────────────────────────────────────────────────┐
│                    DÉVELOPPEMENT LOCAL                       │
│  ┌──────────────┐      ┌──────────────┐                    │
│  │   app.py     │◄────►│  Docker      │                    │
│  │ requirements │      │  Container   │                    │
│  └──────────────┘      └──────────────┘                    │
│         │                      │                            │
│         ▼                      ▼                            │
│    git commit             docker build                      │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼ git push
┌─────────────────────────────────────────────────────────────┐
│                        GITHUB                                │
│  ┌──────────────┐      ┌──────────────┐                    │
│  │   CI Tests   │      │ Docker Build │                    │
│  │  (pytest)    │      │   & Push     │                    │
│  └──────────────┘      └──────────────┘                    │
│         │                      │                            │
│         ▼                      ▼                            │
│    Tests Pass            ghcr.io Image                      │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼ Auto Deploy
┌─────────────────────────────────────────────────────────────┐
│                    STREAMLIT CLOUD                           │
│  ┌──────────────────────────────────────────────────────┐  │
│  │  https://yourapp.streamlit.app                       │  │
│  │  ┌────────────┐  ┌────────────┐  ┌────────────┐    │  │
│  │  │   UI       │  │ Recommender│  │  Groq AI   │    │  │
│  │  │  Streamlit │◄─┤  Engine    │◄─┤  Assistant │    │  │
│  │  └────────────┘  └────────────┘  └────────────┘    │  │
│  │         ▲               ▲                            │  │
│  │         │               │                            │  │
│  │    movies.csv      Secrets (.env)                    │  │
│  └──────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
                    👥 UTILISATEURS
```

---

## 🚀 Prochaines Étapes

### Améliorations Possibles
1. **Monitoring:** Ajouter Google Analytics
2. **Feedback:** Système de notation des recommandations
3. **Cache:** Optimiser avec Redis pour les recommandations
4. **API:** Créer une API REST avec FastAPI
5. **Mobile:** PWA pour utilisation offline
6. **A/B Testing:** Tester différents algorithmes

### Scaling
- **Streamlit Cloud:** Gratuit jusqu'à 1GB RAM
- **Upgrade:** Streamlit Cloud Plus pour plus de ressources
- **Alternative:** Deploy sur AWS/GCP/Azure avec Docker

---

## 📞 Support & Resources

### Documentation
- **Streamlit:** https://docs.streamlit.io
- **Docker:** https://docs.docker.com
- **GitHub Actions:** https://docs.github.com/actions

### APIs
- **Groq:** https://console.groq.com
- **TMDb:** https://www.themoviedb.org/settings/api

### Community
- **Streamlit Forum:** https://discuss.streamlit.io
- **GitHub Issues:** Votre repository > Issues

---

## ✅ Résumé

Vous avez maintenant:
- ✅ Application dockerisée
- ✅ CI/CD automatisé (tests + build)
- ✅ Déploiement Streamlit Cloud
- ✅ URL publique partageable
- ✅ Monitoring via GitHub Actions

**Félicitations! 🎉 Votre application est en production!**

---

**Version:** 2.0 Final
**Date:** 23 Octobre 2025
**Auteur:** Guide de Déploiement CinéMatch
**Statut:** ✅ Production Ready
