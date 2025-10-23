# ⚡ Référence Rapide - Déploiement CinéMatch

**Guide ultra-rapide pour déployer en 10 minutes!**

---

## 🚀 Déploiement Express (10 min)

### 1️⃣ Test Docker Local (2 min)

```bash
cd movie-recommender-mvp
docker-compose up
```
➡️ Ouvrir: http://localhost:8501
➡️ Tester les recommandations
➡️ `Ctrl+C` pour arrêter

### 2️⃣ Push sur GitHub (3 min)

```bash
# Créer repo sur github.com/new
# Puis:
git init
git add .
git commit -m "Initial commit"
git remote add origin https://github.com/YOUR_USERNAME/cinematch.git
git push -u origin main
```

### 3️⃣ Déployer Streamlit Cloud (5 min)

1. **Aller sur:** https://share.streamlit.io
2. **Sign in** avec GitHub
3. **New app** ➡️ Sélectionner votre repo
4. **Main file:** `app.py`
5. **Advanced Settings > Secrets:**
   ```toml
   GROQ_API_KEY = "gsk_votre_cle_groq_ici"
   TMDB_API_KEY = "votre_cle_tmdb_ici"
   ```
6. **Deploy!**

✅ **C'est fait!** Votre app est en ligne!

---

## 📋 Commandes Essentielles

### Docker

```bash
# Test complet
docker-compose up

# Arrière-plan
docker-compose up -d

# Arrêter
docker-compose down

# Voir logs
docker-compose logs -f
```

### Git

```bash
# Push changements
git add .
git commit -m "Update: description"
git push

# Voir status
git status
```

### Python

```bash
# Activer venv (Windows)
.\venv\Scripts\activate

# Activer venv (Linux/Mac)
source venv/bin/activate

# Lancer app
streamlit run app.py
```

---

## 🔍 Vérifications Rapides

### ✅ Avant Déploiement
- [ ] `docker-compose up` fonctionne
- [ ] Tests passent: `python test_assistant.py`
- [ ] `.env` contient les clés API

### ✅ Après Déploiement
- [ ] App accessible via URL Streamlit Cloud
- [ ] Recommandations fonctionnent
- [ ] Assistant répond
- [ ] Affiches s'affichent

---

## 🛠️ Dépannage Express

### Problème: Docker ne démarre pas
```bash
# Vérifier Docker Desktop est lancé
docker --version
docker-compose --version
```

### Problème: App Streamlit Cloud erreur
1. App menu (⋮) ➡️ **Manage app** ➡️ **Logs**
2. Vérifier **Secrets** sont corrects
3. **Reboot app**

### Problème: Assistant ne répond pas
1. Vérifier secrets Streamlit Cloud:
   - Format: `GROQ_API_KEY = "gsk_..."`
2. Tester clé: https://console.groq.com/keys

---

## 🔗 Liens Utiles

| Resource | URL |
|----------|-----|
| **Streamlit Cloud** | https://share.streamlit.io |
| **Groq Console** | https://console.groq.com |
| **TMDb API** | https://www.themoviedb.org/settings/api |
| **Docker Hub** | https://hub.docker.com |
| **GitHub Actions** | https://github.com/YOUR_USERNAME/cinematch/actions |

---

## 📊 Architecture Simple

```
Local Dev ➡️ Docker Test ➡️ GitHub Push ➡️ Streamlit Cloud Deploy
   ↓             ↓                ↓                    ↓
app.py      Container        CI Tests            Production!
```

---

## 🎯 Workflows GitHub Actions

### CI - Tests
- **Trigger:** Push sur main/develop
- **Actions:** Installe deps ➡️ Run tests
- **Résultat:** ✅ ou ❌

### Docker Build & Push
- **Trigger:** Push sur main, tag v*
- **Actions:** Build image ➡️ Push ghcr.io
- **Utilisation:**
  ```bash
  docker pull ghcr.io/YOUR_USERNAME/cinematch:latest
  ```

---

## 📈 Quotas & Limites

| Service | Limite Gratuite |
|---------|-----------------|
| **Streamlit Cloud** | 1GB RAM, 1 app publique |
| **Groq API** | ~30 req/min par modèle |
| **TMDb API** | 40 req/10s |
| **GitHub Actions** | 2000 min/mois |

---

## 🎉 Checklist Succès

- [x] Docker fonctionne localement
- [x] Code sur GitHub
- [x] CI/CD passe (✅ verts)
- [x] Streamlit Cloud déployé
- [x] Secrets configurés
- [x] URL partageable

**Félicitations! Votre app est LIVE! 🚀**

---

**Pour plus de détails:** Voir [DEPLOY_GUIDE.md](DEPLOY_GUIDE.md)
