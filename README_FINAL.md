# 🎬 CinéMatch - Assistant IA de Recommandation de Films

![Status](https://img.shields.io/badge/Status-Production%20Ready-brightgreen)
![Python](https://img.shields.io/badge/Python-3.13-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-1.50-red)
![License](https://img.shields.io/badge/License-Educational-yellow)

**Un système de recommandation de films intelligent avec assistant IA conversationnel**

---

## 🌟 Fonctionnalités Principales

### 🎯 Recommandations de Films
- **Algorithme**: Similarité cosinus sur les genres
- **Dataset**: MovieLens (9,742 films)
- **Personnalisation**: 3-12 recommandations ajustables
- **Scores**: Pourcentage de similarité affiché
- **Visuels**: Affiches de films via TMDb API

### 🤖 Assistant IA Conversationnel
- **3 modèles Groq** ultra-rapides (même API):
  - ⚡ Llama 3.3 70B (Recommandé)
  - 🚀 Llama 3.1 8B (Ultra-rapide)
  - 🎯 Mixtral 8x7B (Contexte long)
- **Spécialisé cinéma**: Refuse poliment les questions hors sujet
- **Support Enter**: Soumission par touche ↵
- **Auto-nettoyage**: Champ effacé après envoi
- **Historique**: Conservation de la conversation
- **Français**: Support excellent de la langue

### 🎨 Interface Moderne
- **Design responsive**: Mobile, tablette, desktop
- **Thème sombre**: Interface élégante et professionnelle
- **Animations**: Effets au survol des cartes
- **Police**: Google Fonts (Poppins)
- **UX optimisée**: Navigation fluide

---

## 🚀 Installation & Démarrage Rapide

### Prérequis
- Python 3.13+
- pip
- Git (optionnel)

### Installation

```bash
# 1. Cloner le projet (ou télécharger)
cd movie-recommender-mvp

# 2. Créer l'environnement virtuel (si pas déjà fait)
python -m venv venv

# 3. Activer l'environnement
# Windows:
.\venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# 4. Installer les dépendances
pip install -r requirements.txt
```

### Configuration

**Fichier `.env` (déjà configuré):**
```bash
# Groq API (Ultra-rapide - 3 modèles)
GROQ_API_KEY=gsk_votre_cle_groq_ici

# TMDb API (Posters de films)
TMDB_API_KEY=votre_cle_tmdb_ici
```

### Données

**Télécharger MovieLens Dataset:**
1. Aller sur: [Kaggle MovieLens](https://www.kaggle.com/datasets/grouplens/movielens-20m-dataset)
2. Télécharger `movies.csv` et `links.csv`
3. Placer dans le dossier du projet

### Lancement

```bash
streamlit run app.py
```

**L'application s'ouvre sur:** `http://localhost:8501`

---

## 📖 Guide d'Utilisation

### 1. Obtenir des Recommandations

1. **Sélectionnez un film** dans le menu déroulant
2. **Ajustez le nombre** de recommandations (slider 3-12)
3. **Activez/désactivez** les affiches (checkbox)
4. **Cliquez** sur "🎯 Obtenir des recommandations"

### 2. Utiliser l'Assistant IA

#### Choisir votre modèle (sidebar):
- **⚡ Llama 3.3 70B** - Recommandé (meilleur qualité)
- **🚀 Llama 3.1 8B** - Ultra-rapide
- **🎯 Mixtral 8x7B** - Conversations longues

#### Poser une question:
1. Tapez votre question dans le champ
2. **Appuyez sur Enter ↵** OU cliquez "📤 Envoyer"
3. L'assistant répond instantanément

#### Exemples de questions acceptées:

✅ **Sur le système:**
- "Comment fonctionne ce système de recommandation?"
- "Explique la similarité cosinus"
- "Pourquoi ces films me sont recommandés?"

✅ **Recommandations:**
- "Recommande-moi des films d'action"
- "Quels sont les meilleurs films de science-fiction?"
- "Je cherche des films d'horreur psychologique"

✅ **Cinéma général:**
- "Qui a réalisé Inception?"
- "Quelle est la différence entre thriller et suspense?"
- "Parle-moi des films Marvel"

❌ **Questions refusées (hors sujet):**
- "Quelle est la capitale du Japon?"
- "Comment faire un gâteau?"
- Questions non liées au cinéma

---

## 🏗️ Architecture Technique

### Stack Technologique

**Backend:**
- **Python 3.13**
- **Streamlit 1.50** - Framework web
- **Pandas 2.3** - Manipulation de données
- **Scikit-learn 1.7** - Algorithme ML

**APIs:**
- **Groq API** - Assistant IA (Llama 3.3, 3.1, Mixtral)
- **TMDb API** - Affiches de films

**Autres:**
- **python-dotenv** - Variables d'environnement
- **Pillow** - Traitement d'images
- **Requests** - Requêtes HTTP

### Algorithme de Recommandation

```python
# 1. Vectorisation des genres
CountVectorizer → Matrice de features

# 2. Calcul de similarité
cosine_similarity(matrice) → Scores de similarité

# 3. Recommandations
Top N films avec scores les plus élevés
```

### Filtre de l'Assistant

```python
# 50+ mots-clés cinéma
is_cinema_related(question) → True/False

# Si False:
"Désolé, je suis spécialisé uniquement dans le cinéma..."
```

---

## 📁 Structure du Projet

```
movie-recommender-mvp/
│
├── 🎯 APPLICATION
│   ├── app.py                    # Application principale (712 lignes)
│   ├── requirements.txt          # Dépendances (8 packages)
│   └── test_assistant.py         # Tests automatisés
│
├── 🔐 CONFIGURATION
│   ├── .env                      # Clés API (Groq configurée)
│   ├── .env.example              # Template
│   └── .gitignore                # Protection secrets
│
├── 📚 DOCUMENTATION
│   ├── README_FINAL.md           # Ce fichier
│   ├── README.md                 # Documentation initiale
│   ├── QUICKSTART.md             # Guide rapide
│   ├── GROQ_ONLY.md              # Guide Groq
│   ├── FIX_ENTER_KEY.md          # Fix touche Enter
│   ├── FIX_GEMINI_MODEL.md       # Historique fix Gemini
│   ├── CHANGELOG.md              # Historique changements
│   └── RESUME_FINAL.md           # Résumé complet
│
├── 📊 DONNÉES
│   ├── movies.csv                # 9,742 films MovieLens
│   ├── links.csv                 # IDs TMDb
│   ├── ratings.csv               # Évaluations utilisateurs
│   └── tags.csv                  # Tags films
│
└── 📂 ENVIRONNEMENT
    └── venv/                     # Environnement virtuel Python
```

---

## 🎨 Captures d'Écran & Interface

### Page Principale
- Header avec dégradé
- Sélection de film
- Slider nombre de recommandations
- Toggle affiches

### Recommandations
- Grille de 3 colonnes (responsive)
- Cartes avec affiches TMDb
- Scores de similarité en %
- Genres du film

### Assistant IA
- Interface de chat moderne
- Messages utilisateur (droite)
- Réponses assistant (gauche)
- Bouton Effacer

### Sidebar
- Sélection modèle IA (3 choix)
- Paramètres recommandations
- Statistiques (films, genres)

---

## ⚙️ Configuration Avancée

### Obtenir votre propre clé Groq

1. **Aller sur:** https://console.groq.com/keys
2. **Créer un compte** (gratuit)
3. **Générer une clé** API
4. **Copier la clé** (commence par `gsk_`)
5. **Remplacer dans `.env`:**
   ```bash
   GROQ_API_KEY=votre_nouvelle_clé
   ```

### Modèles Groq Disponibles

| Modèle | Taille | Vitesse | Qualité | Usage |
|--------|--------|---------|---------|-------|
| `llama-3.3-70b-versatile` | 70B | ⚡⚡⚡⚡ | ⭐⭐⭐⭐⭐ | Général |
| `llama-3.1-8b-instant` | 8B | ⚡⚡⚡⚡⚡ | ⭐⭐⭐⭐ | Rapide |
| `mixtral-8x7b-32768` | 8x7B | ⚡⚡⚡⚡ | ⭐⭐⭐⭐⭐ | Contexte |

### Personnaliser le Filtre Cinéma

**Ajouter des mots-clés dans `app.py` (ligne 368-380):**
```python
cinema_keywords = [
    'film', 'movie', 'cinéma', 'actor', ...
    'votre_mot_clé'  # Ajoutez ici
]
```

---

## 🧪 Tests

### Tests Automatisés

```bash
python test_assistant.py
```

**Résultat attendu:** ✅ 20/20 tests réussis
- 10 questions cinéma acceptées
- 10 questions hors sujet refusées

### Tests Manuels

**Checklist:**
- [ ] App se lance sans erreur
- [ ] Recommandations fonctionnent
- [ ] Affiches s'affichent (TMDb)
- [ ] Assistant Groq répond (< 1s)
- [ ] Touche Enter fonctionne
- [ ] Champ se nettoie après envoi
- [ ] Bouton Effacer fonctionne
- [ ] Questions hors sujet refusées
- [ ] Interface responsive

---

## 🔧 Dépannage

### Problème: "Clé API manquante"
**Solution:** Vérifiez le fichier `.env`
```bash
cat .env
# Doit contenir: GROQ_API_KEY=gsk_...
```

### Problème: Assistant ne répond pas
**Solutions:**
1. Vérifiez votre connexion Internet
2. Testez votre clé API: https://console.groq.com/keys
3. Relancez l'application

### Problème: Affiches ne s'affichent pas
**Normal!** Certains vieux films n'ont pas d'affiche sur TMDb.
Un placeholder apparaît à la place.

### Problème: Application lente
**Causes possibles:**
- Premier chargement (calcul matrice similarité)
- Nombreuses recommandations (>10)
- Connexion Internet lente (affiches)

**Solution:** Le cache Streamlit accélère les requêtes suivantes.

---

## 📊 Performances

| Métrique | Valeur |
|----------|--------|
| **Temps de chargement initial** | 2-3 secondes |
| **Calcul recommandations** | < 100ms (avec cache) |
| **Réponse Groq Llama 3.3** | < 1 seconde |
| **Réponse Groq Llama 3.1** | < 500ms |
| **Chargement affiche** | 200-500ms/image |
| **Films disponibles** | 9,742 |
| **Genres uniques** | 20 |

---

## 🎯 Roadmap

### ✅ Implémenté
- [x] Système de recommandation (similarité cosinus)
- [x] Assistant IA (3 modèles Groq)
- [x] Interface moderne responsive
- [x] Affiches de films (TMDb)
- [x] Support touche Enter
- [x] Filtre questions cinéma
- [x] Tests automatisés
- [x] Documentation complète

### 🚧 Améliorations Futures
- [ ] Filtrage collaboratif (user-based)
- [ ] Historique des recommandations
- [ ] Export liste films (PDF/CSV)
- [ ] Système de notation
- [ ] Recommandations par acteur/réalisateur
- [ ] Mode hors ligne
- [ ] Base de données utilisateurs
- [ ] Déploiement Streamlit Cloud

---

## 🤝 Contribution

Ce projet est à usage éducatif. Améliorations bienvenues!

### Comment contribuer:
1. Fork le projet
2. Créer une branche (`git checkout -b feature/amelioration`)
3. Commit (`git commit -m 'Ajout fonctionnalité'`)
4. Push (`git push origin feature/amelioration`)
5. Pull Request

---

## 📝 Licence

**Usage éducatif et personnel**

- Code: Libre d'utilisation
- Données MovieLens: [Licence GroupLens](https://grouplens.org/datasets/movielens/)
- Affiches TMDb: [Licence TMDb](https://www.themoviedb.org/settings/api)
- Groq API: [Terms of Service](https://groq.com/terms/)

---

## 👨‍💻 Crédits

### Développement
- **Framework**: Streamlit
- **Algorithme**: Similarité cosinus (Scikit-learn)
- **IA**: Groq (Llama 3.3, 3.1, Mixtral)

### Données & APIs
- **Films**: MovieLens (GroupLens Research)
- **Affiches**: TMDb API
- **IA**: Groq API

### Design
- **Police**: Google Fonts (Poppins)
- **Icônes**: Emojis Unicode
- **Couleurs**: Palette personnalisée

---

## 📞 Support

### Documentation
- [QUICKSTART.md](QUICKSTART.md) - Guide démarrage rapide
- [GROQ_ONLY.md](GROQ_ONLY.md) - Guide complet Groq
- [FIX_ENTER_KEY.md](FIX_ENTER_KEY.md) - Détails touche Enter

### Resources
- **Groq Console**: https://console.groq.com
- **TMDb API**: https://www.themoviedb.org/settings/api
- **MovieLens**: https://grouplens.org/datasets/movielens/
- **Streamlit Docs**: https://docs.streamlit.io

---

## 🎬 Conclusion

**CinéMatch** est un système de recommandation de films complet et moderne, combinant:
- ✅ Algorithme ML performant
- ✅ Assistant IA conversationnel
- ✅ Interface utilisateur intuitive
- ✅ Configuration simple
- ✅ Performance optimale

**Prêt pour une utilisation en production!**

---

**Version:** 2.0 Final
**Date:** 23 Octobre 2025
**Statut:** ✅ Production Ready
**Tech Stack:** Python 3.13 | Streamlit 1.50 | Groq API

---

<div align="center">

**Développé avec ❤️ et IA**

🎬 **Bon Cinéma!** 🍿

</div>
