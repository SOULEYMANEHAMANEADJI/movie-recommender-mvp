# 🎬 CinéMatch - Système de Recommandation de Films IA

Application web moderne de recommandation de films utilisant l'algorithme de similarité cosinus et des assistants IA conversationnels.

## ✨ Fonctionnalités

- 🎯 **Recommandations personnalisées** basées sur les genres de films
- 🤖 **Assistant IA conversationnel** avec support multi-modèles (Gemini, Groq, Hugging Face)
- 🖼️ **Affiches de films** via l'API TMDb
- 📱 **Design responsive** (mobile, tablette, desktop)
- 🎨 **Interface moderne** avec animations et dégradés
- ⚡ **Performance optimisée** avec mise en cache

## 🚀 Installation

### 1. Cloner le projet et installer les dépendances

```bash
# Créer un environnement virtuel
python -m venv venv

# Activer l'environnement virtuel
# Windows:
.\venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Installer les dépendances
pip install -r requirements.txt
```

### 2. Configurer les clés API

Copier le fichier `.env.example` en `.env` et ajouter vos clés API :

```bash
cp .env.example .env
```

#### 📝 Comment obtenir les clés API gratuites :

##### 🚀 **Google Gemini** (Recommandé - Très performant)
1. Aller sur [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Se connecter avec votre compte Google
3. Cliquer sur "Get API Key"
4. Copier la clé et la mettre dans `.env` :
   ```
   GOOGLE_GEMINI_API_KEY=votre_clé_ici
   ```

##### ⚡ **Groq** (Ultra-rapide avec Llama 3)
1. Aller sur [Groq Console](https://console.groq.com/keys)
2. Créer un compte gratuit
3. Générer une API Key
4. Copier la clé et la mettre dans `.env` :
   ```
   GROQ_API_KEY=votre_clé_ici
   ```

##### 🤗 **Hugging Face** (Accès à de nombreux modèles)
1. Aller sur [Hugging Face](https://huggingface.co/settings/tokens)
2. Créer un compte
3. Créer un nouveau token (Read access suffit)
4. Copier le token et le mettre dans `.env` :
   ```
   HUGGINGFACE_API_KEY=votre_token_ici
   ```

### 3. Télécharger le dataset MovieLens

1. Aller sur [Kaggle MovieLens](https://www.kaggle.com/datasets/grouplens/movielens-20m-dataset)
2. Télécharger le dataset (version small ou 20M)
3. Extraire les fichiers `movies.csv` et `links.csv` dans le dossier du projet

## 🎮 Utilisation

Lancer l'application :

```bash
streamlit run app.py
```

L'application s'ouvrira dans votre navigateur à l'adresse `http://localhost:8501`

### Interface utilisateur :

1. **Sélectionner un film** que vous avez aimé
2. **Choisir le nombre de recommandations** (3-12)
3. **Activer/Désactiver les affiches** de films
4. **Sélectionner le moteur IA** pour l'assistant
5. **Poser des questions** à l'assistant sur les films

### Exemples de questions pour l'assistant :

- "Comment fonctionne ce système de recommandation ?"
- "Pourquoi ces films me sont recommandés ?"
- "Recommande-moi des films d'action !"
- "Quelle est la différence entre les genres ?"

## 🛠️ Technologies utilisées

- **Frontend:** Streamlit, HTML/CSS personnalisé
- **Backend:** Python, Pandas, Scikit-learn
- **IA:** Google Gemini, Groq (Llama 3), Hugging Face
- **APIs:** TMDb (affiches de films)
- **Algorithme:** Similarité cosinus sur les genres de films

## 📊 Structure du projet

```bash
movie-recommender-mvp/
├── app.py                 # Application principale
├── requirements.txt       # Dépendances Python
├── .env                   # Configuration des clés API (à créer)
├── .env.example           # Exemple de configuration
├── movies.csv            # Dataset MovieLens (à télécharger)
├── links.csv             # Liens TMDb (à télécharger)
└── README.md             # Ce fichier
```

## 🎯 Comment ça marche ?

### Système de recommandation

L'application utilise le **filtrage basé sur le contenu** (Content-Based Filtering) :

1. **Vectorisation** : Les genres de films sont convertis en vecteurs numériques
2. **Similarité cosinus** : Calcul de la similarité entre les films basée sur leurs genres
3. **Recommandations** : Sélection des N films les plus similaires

### Assistant IA

L'assistant utilise des modèles de langage génératifs pour :
- Expliquer le fonctionnement du système
- Répondre aux questions sur les films
- Suggérer des films par genre
- Discuter de cinéma de manière interactive

## 🔒 Sécurité

- Les clés API sont stockées dans `.env` (non versionné)
- Utilisation de variables d'environnement
- Timeout sur les requêtes API
- Gestion des erreurs robuste

## 📝 Notes

- **Limites API gratuites :**
  - Gemini : 60 requêtes/minute
  - Groq : ~30 requêtes/minute
  - Hugging Face : Peut être lent selon le modèle

- **Performance :**
  - Le cache Streamlit accélère les recommandations
  - Les affiches sont mises en cache
  - La matrice de similarité n'est calculée qu'une fois

## 🤝 Contribution

N'hésitez pas à ouvrir des issues ou des pull requests pour améliorer l'application !

## 📄 Licence

Ce projet est à usage éducatif et personnel.

---

**Développé avec ❤️ et IA** | Données : MovieLens | Posters : TMDb
