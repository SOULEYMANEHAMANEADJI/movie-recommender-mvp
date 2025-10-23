# 🎬 CinéMatch - Movie Recommendation System

[![CI Tests](https://github.com/SOULEYMANEHAMANEADJI/movie-recommender-mvp/actions/workflows/ci.yml/badge.svg)](https://github.com/SOULEYMANEHAMANEADJI/movie-recommender-mvp/actions/workflows/ci.yml)
[![Docker Build](https://github.com/SOULEYMANEHAMANEADJI/movie-recommender-mvp/actions/workflows/docker.yml/badge.svg)](https://github.com/SOULEYMANEHAMANEADJI/movie-recommender-mvp/actions/workflows/docker.yml)
[![Python 3.13](https://img.shields.io/badge/python-3.13-blue.svg)](https://www.python.org/downloads/release/python-3130/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.40-FF4B4B.svg)](https://streamlit.io)

Un système de recommandation de films intelligent avec assistant IA conversationnel, construit avec Streamlit, scikit-learn, et Groq AI.

![CinéMatch Screenshot](image.png)

## ✨ Fonctionnalités

- 🎯 **Recommandations intelligentes** basées sur la similarité cosinus
- 🤖 **Assistant IA spécialisé cinéma** avec 3 modèles Groq (Llama 3.3 70B, Llama 3.1 8B, Mixtral 8x7B)
- 🖼️ **Affiches de films** via TMDb API
- 📊 **Dataset MovieLens** avec 9,742 films
- ⚡ **Réponses instantanées** (< 1 seconde)
- 📱 **Interface moderne** et responsive
- 🐳 **Docker ready** avec CI/CD complet

## 🚀 Déploiement Rapide

### Streamlit Cloud (GRATUIT - Recommandé)

1. Fork ce repository
2. Connectez-vous à [Streamlit Cloud](https://share.streamlit.io)
3. Nouvelle app → Votre repo → `app.py`
4. Ajoutez vos secrets (Groq API, TMDb API)
5. Deploy! 🎉

[Guide complet de déploiement →](DEPLOY_GUIDE.md)

### Docker (Local)

```bash
git clone https://github.com/SOULEYMANEHAMANEADJI/movie-recommender-mvp.git
cd movie-recommender-mvp
# Créer .env avec vos clés API
docker-compose up
```

Ouvrir http://localhost:8501

## 🔑 Clés API Gratuites

### Groq API (Requis)
- [console.groq.com/keys](https://console.groq.com/keys)
- ~30 requêtes/min gratuit

### TMDb API (Requis)
- [themoviedb.org](https://www.themoviedb.org/signup)
- 40 requêtes/10s gratuit

## 📋 Installation Locale

```bash
# Clone
git clone https://github.com/SOULEYMANEHAMANEADJI/movie-recommender-mvp.git
cd movie-recommender-mvp

# Environnement virtuel
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

# Install
pip install -r requirements.txt

# Créer .env avec:
# GROQ_API_KEY=votre_cle
# TMDB_API_KEY=votre_cle

# Run
streamlit run app.py
```

## 🛠️ Stack Technique

- Python 3.13
- Streamlit 1.40
- scikit-learn (cosine similarity)
- Groq API (Llama 3.3 70B, Llama 3.1 8B, Mixtral 8x7B)
- TMDb API
- Docker + GitHub Actions CI/CD

## 📖 Documentation

| Document | Description |
|----------|-------------|
| [DEPLOY_GUIDE.md](DEPLOY_GUIDE.md) | Guide de déploiement complet (20+ pages) |
| [QUICKREF_DEPLOY.md](QUICKREF_DEPLOY.md) | Référence rapide (10 min) |
| [DEPLOYMENT_SUMMARY.md](DEPLOYMENT_SUMMARY.md) | Résumé du déploiement |
| [README_FINAL.md](README_FINAL.md) | Documentation complète |

## 🧪 Tests

```bash
python test_assistant.py  # 20/20 tests passent
```

## 📁 Structure

```
├── app.py                  # Application principale
├── requirements.txt        # Dépendances
├── Dockerfile             # Configuration Docker
├── docker-compose.yml     # Orchestration
├── .streamlit/config.toml # Configuration Streamlit
├── .github/workflows/     # CI/CD
│   ├── ci.yml            # Tests automatisés
│   └── docker.yml        # Build & Push Docker
└── scripts/              # Scripts de déploiement
```

## 🎯 Utilisation

1. **Recommandations**: Sélectionnez un film → Obtenez des suggestions similaires
2. **Assistant IA**: Posez des questions sur le cinéma → Réponses instantanées

## 🐳 Docker

```bash
# Build
docker build -t cinematch:latest .

# Run
docker run -p 8501:8501 \
  -e GROQ_API_KEY=votre_cle \
  -e TMDB_API_KEY=votre_cle \
  cinematch:latest

# Docker Compose
docker-compose up -d
```

## 🔄 CI/CD

- **CI Tests**: Auto tests sur push
- **Docker Build**: Build & push vers ghcr.io

```bash
# Pull l'image
docker pull ghcr.io/souleymanehamaneadji/movie-recommender-mvp:latest
```

## 🤝 Contribution

Les PRs sont les bienvenues!

1. Fork le projet
2. Créez une branche (`git checkout -b feature/AmazingFeature`)
3. Commit (`git commit -m 'Add AmazingFeature'`)
4. Push (`git push origin feature/AmazingFeature`)
5. Ouvrez une Pull Request

## 📜 Licence

MIT License - Voir [LICENSE](LICENSE)

## 👤 Auteur

**SOULEYMANE HAMANE ADJI**
- GitHub: [@SOULEYMANEHAMANEADJI](https://github.com/SOULEYMANEHAMANEADJI)

## 🙏 Remerciements

- [MovieLens](https://grouplens.org/datasets/movielens/) - Dataset
- [Groq](https://groq.com) - Infrastructure IA
- [TMDb](https://www.themoviedb.org) - API Posters
- [Streamlit](https://streamlit.io) - Framework

---

⭐ **Star ce repo si ça vous aide!**

**Construit avec ❤️ et Python**
