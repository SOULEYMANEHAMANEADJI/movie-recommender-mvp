### **Prompt : Développement et Déploiement d'un MVP de Système de Recommandation de Films**

**ROLE** : Acteur en Data Science, spécialisé en prototypage rapide et MLOps.

**OBJECTIF** : Construire, tester et déployer un MVP (Minimum Viable Product) d'une application web de recommandation de films en utilisant une approche de filtrage basé sur le contenu. L'application doit être fonctionnelle, hébergée publiquement et construite exclusivement avec des outils gratuits.

**CONTEXTE ET DIRECTIVES** :

* Suivre chaque étape scrupuleusement. Ne pas sauter d'étapes.
* Le code doit être clair, commenté et organisé dans un unique fichier principal `app.py` pour la simplicité du MVP.
* Le déploiement final doit se faire sur Streamlit Community Cloud, en utilisant un repository GitHub public.
* Prioriser la rapidité de développement et la fonctionnalité parfaite du MVP, pas l'optimisation des performances ou des algorithmes complexes.

---

### **PHASE 1 : CONFIGURATION DE L'ENVIRONNEMENT DE PROJET**

**ACTION** : Mettre en place l'espace de travail et installer les dépendances.

1. **Créer le répertoire du projet** :
    Ouvrez un terminal et exécutez les commandes suivantes pour créer et naviguer dans le dossier du projet.

    ```bash
    mkdir movie-recommender-mvp
    cd movie-recommender-mvp
    ```

2. **Créer et activer un environnement virtuel Python** :
    Cela isole les dépendances du projet.

    ```bash
    # Pour macOS/Linux
    python3 -m venv venv
    source venv/bin/activate

    # Pour Windows
    python -m venv venv
    .\venv\Scripts\activate
    ```

3. **Créer le fichier `requirements.txt`** :
    Créez un fichier nommé `requirements.txt` et ajoutez-y les bibliothèques nécessaires. C'est crucial pour le déploiement.

    ```python
    streamlit
    pandas
    scikit-learn
    ```

4. **Installer les dépendances** :
    Installez les paquets listés dans le fichier.

    ```bash
    pip install -r requirements.txt
    ```

---

### **PHASE 2 : ACQUISITION ET PRÉPARATION DES DONNÉES**

**ACTION** : Obtenir le dataset et le préparer pour le modèle.

1. **Télécharger le dataset** :
    Allez sur [Kaggle : MovieLens Small Latest Dataset](https://www.kaggle.com/datasets/shubhammehta21/movie-lens-small-latest-dataset) et téléchargez le fichier `ml-latest-small.zip`.

2. **Extraire les fichiers** :
    Décompressez l'archive et copiez les fichiers `movies.csv` et `links.csv` dans votre répertoire de projet `movie-recommender-mvp`.

3. **Préparer les données (script de prétraitement)** :
    Créez un script Python (par exemple, `prepare_data.py`) pour nettoyer et combiner les données. Pour ce MVP, nous allons simplement utiliser `movies.csv`. Le script `app.py` s'occupera du reste. Cette étape est surtout pour s'assurer que les données sont au bon endroit.

---

### **PHASE 3 : DÉVELOPPEMENT DU MOTEUR DE RECOMMANDATION**

**ACTION** : Écrire la logique de recommandation basée sur la similarité des genres.

1. **Méthodologie** : Nous utiliserons `CountVectorizer` pour transformer les genres de films en vecteurs et `cosine_similarity` de Scikit-learn pour mesurer la similarité entre les films.

2. **Implémentation dans `app.py`** :
    Créez le fichier `app.py` et ajoutez le code suivant. Les commentaires expliquent chaque partie.

    ```python
    # app.py

    # --- IMPORTATIONS ---
    import streamlit as st
    import pandas as pd
    from sklearn.feature_extraction.text import CountVectorizer
    from sklearn.metrics.pairwise import cosine_similarity

    # --- CHARGEMENT ET PRÉTRAITEMENT DES DONNÉES ---
    @st.cache_data
    def load_data():
        """Charge les données des films depuis le fichier CSV."""
        movies = pd.read_csv('movies.csv')
        return movies

    @st.cache_resource
    def create_similarity_matrix(df):
        """Crée la matrice de similarité cosinus basée sur les genres."""
        # Remplacer les '|' par un espace pour que CountVectorizer traite chaque genre comme un mot
        df['genres'] = df['genres'].str.replace('|', ' ')
        
        # Créer une matrice de comptage des genres
        cv = CountVectorizer()
        count_matrix = cv.fit_transform(df['genres'])
        
        # Calculer la similarité cosinus
        cosine_sim = cosine_similarity(count_matrix)
        return cosine_sim

    # --- FONCTION DE RECOMMANDATION ---
    def get_recommendations(title, df, cosine_sim, num_recommendations=5):
        """Retourne une liste de films recommandés basés sur un titre."""
        # Obtenir l'index du film qui correspond au titre
        try:
            idx = df[df['title'] == title].index[0]
        except IndexError:
            return ["Film non trouvé. Veuillez vérifier le titre."]

        # Obtenir les scores de similarité par paire pour tous les films avec ce film
        sim_scores = list(enumerate(cosine_sim[idx]))

        # Trier les films basés sur les scores de similarité
        sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)

        # Obtenir les scores des 10 films les plus similaires (on exclut le premier qui est le film lui-même)
        sim_scores = sim_scores[1:num_recommendations+1]

        # Obtenir les indices des films
        movie_indices = [i[0] for i in sim_scores]

        # Retourner les titres des films les plus similaires
        return df['title'].iloc[movie_indices].tolist()

    # --- INTERFACE UTILISATEUR STREAMLIT ---
    def main():
        st.title("🎬 Système de Recommandation de Films (MVP)")
        st.markdown("Sélectionnez un film pour obtenir des recommandations basées sur des genres similaires.")

        # Charger les données et la matrice de similarité
        movies_df = load_data()
        similarity_matrix = create_similarity_matrix(movies_df)

        # Créer une liste déroulante pour la sélection du film
        movie_list = movies_df['title'].values
        selected_movie = st.selectbox("Choisissez un film :", movie_list)

        # Bouton pour déclencher la recommandation
        if st.button("Recommander"):
            recommendations = get_recommendations(selected_movie, movies_df, similarity_matrix)
            
            st.subheader(f"Films recommandés pour '{selected_movie}':")
            if recommendations and recommendations[0] != "Film non trouvé. Veuillez vérifier le titre.":
                for movie in recommendations:
                    st.write(f"- {movie}")
            else:
                st.error(recommendations[0])

    # --- POINT D'ENTRÉE ---
    if __name__ == "__main__":
        main()
    ```

---

### **PHASE 4 : TEST LOCAL**

**ACTION** : Exécuter et tester l'application sur votre machine.

1. **Lancer l'application** :
    Dans votre terminal (avec l'environnement virtuel activé), exécutez la commande :

    ```bash
    streamlit run app.py
    ```

2. **Vérifier le fonctionnement** :
    Votre navigateur devrait s'ouvrir automatiquement sur l'adresse `http://localhost:8501`.
    * Testez la sélection de différents films.
    * Cliquez sur le bouton "Recommander" et vérifiez que les résultats s'affichent correctement.
    * Testez un cas limite (ex: un film avec un genre très rare).

---

### **PHASE 5 : DÉPLOIEMENT SUR STREAMLIT COMMUNITY CLOUD**

**ACTION** : Mettre l'application en ligne pour un accès public.

1. **Initialiser un repository Git** :

    ```bash
    git init
    git add .
    git commit -m "Initial commit of movie recommender MVP"
    ```

2. **Créer un repository sur GitHub** :
    * Allez sur [GitHub](https://github.com) et créez un nouveau repository public (ex: `movie-recommender-mvp`).
    * Ne cochez pas "Add a README file".

3. **Pousser le code vers GitHub** :
    Suivez les instructions fournies par GitHub après la création du repo, qui ressembleront à ceci :

    ```bash
    git remote add origin https://github.com/VOTRE_USERNAME/movie-recommender-mvp.git
    git branch -M main
    git push -u origin main
    ```

4. **Déployer sur Streamlit Cloud** :
    * Allez sur [Streamlit Community Cloud](https://streamlit.io/cloud).
    * Connectez-vous avec votre compte GitHub.
    * Cliquez sur **"New app"**.
    * Dans le formulaire :
        * **Repository** : Sélectionnez `movie-recommender-mvp`.
        * **Branch** : `main`.
        * **Main file path** : `app.py`.
    * Cliquez sur **"Deploy!"**.

5. **Validation finale** :
    Streamlit Cloud va construire et déployer votre application. Une fois terminé, vous recevrez une URL publique (ex: `https://votre-username-movie-recommender-mvp-app.streamlit.app`). Partagez ce lien !

---

### **PHASE 6 : PROCHAINES ÉTAPES (POST-MVP)**

**ACTION** : Identifier les améliorations possibles pour les itérations futures.

* **Amélioration 1 : Afficher les affiches de films** en utilisant l'API TMDB et le fichier `links.csv`.
* **Amélioration 2 : Implémenter un filtrage collaboratif** en utilisant le fichier `ratings.csv` pour des recommandations personnalisées.
* **Amélioration 3 : Ajouter un système de notation** pour que les utilisateurs puissent donner leur avis et affiner les recommandations en temps réel.
