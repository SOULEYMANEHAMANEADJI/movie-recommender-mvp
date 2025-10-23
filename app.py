import streamlit as st
import pandas as pd
import os
import requests
from PIL import Image
from io import BytesIO
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import google.generativeai as genai
from groq import Groq
from dotenv import load_dotenv

# Charger les variables d'environnement
load_dotenv()

# --- CONFIGURATION DE LA PAGE ---
st.set_page_config(
    page_title="CinéMatch - Recommandations de Films IA",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- STYLES CSS PERSONNALISÉS ---
st.markdown("""
<style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600;700&display=swap');

    /* Variables CSS */
    :root {
        --primary-color: #FF6B6B;
        --secondary-color: #4ECDC4;
        --accent-color: #FFE66D;
        --dark-bg: #1A1A2E;
        --card-bg: #16213E;
        --text-primary: #EAEAEA;
        --text-secondary: #A0A0A0;
    }

    /* Global Styles */
    * {
        font-family: 'Poppins', sans-serif;
    }

    .main {
        background: linear-gradient(135deg, #1A1A2E 0%, #16213E 100%);
    }

    /* Header Styling */
    .app-header {
        background: linear-gradient(135deg, var(--primary-color) 0%, var(--secondary-color) 100%);
        padding: 2rem;
        border-radius: 15px;
        text-align: center;
        margin-bottom: 2rem;
        box-shadow: 0 8px 32px rgba(255, 107, 107, 0.3);
    }

    .app-header h1 {
        color: white;
        font-size: 3rem;
        font-weight: 700;
        margin: 0;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
    }

    .app-header p {
        color: rgba(255,255,255,0.9);
        font-size: 1.2rem;
        margin-top: 0.5rem;
    }

    /* Movie Card Styling */
    .movie-card {
        background: var(--card-bg);
        border-radius: 15px;
        padding: 1.5rem;
        margin-bottom: 1rem;
        box-shadow: 0 4px 16px rgba(0,0,0,0.3);
        transition: transform 0.3s ease, box-shadow 0.3s ease;
        border: 1px solid rgba(78, 205, 196, 0.2);
    }

    .movie-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 8px 24px rgba(78, 205, 196, 0.4);
    }

    .movie-title {
        color: var(--primary-color);
        font-size: 1.3rem;
        font-weight: 600;
        margin-bottom: 0.5rem;
    }

    .movie-genres {
        color: var(--text-secondary);
        font-size: 0.9rem;
        margin-bottom: 0.5rem;
    }

    .similarity-badge {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 0.5rem 1rem;
        border-radius: 20px;
        font-weight: 600;
        display: inline-block;
        margin-top: 0.5rem;
    }

    /* Poster Image Styling */
    .poster-container {
        position: relative;
        border-radius: 15px;
        overflow: hidden;
        box-shadow: 0 8px 24px rgba(0,0,0,0.4);
        transition: transform 0.3s ease;
    }

    .poster-container:hover {
        transform: scale(1.05);
    }

    .poster-placeholder {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        height: 400px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 4rem;
        border-radius: 15px;
    }

    /* Chat Interface */
    .chat-container {
        background: var(--card-bg);
        border-radius: 15px;
        padding: 1.5rem;
        margin-top: 1rem;
        border: 1px solid rgba(78, 205, 196, 0.2);
    }

    .chat-message {
        padding: 1rem;
        border-radius: 10px;
        margin-bottom: 1rem;
    }

    .user-message {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        margin-left: 2rem;
    }

    .assistant-message {
        background: rgba(78, 205, 196, 0.1);
        color: var(--text-primary);
        margin-right: 2rem;
        border-left: 4px solid var(--secondary-color);
    }

    /* Responsive Design */
    @media (max-width: 768px) {
        .app-header h1 {
            font-size: 2rem;
        }

        .app-header p {
            font-size: 1rem;
        }

        .movie-card {
            padding: 1rem;
        }

        .poster-placeholder {
            height: 300px;
        }
    }

    /* Custom Streamlit Elements */
    .stButton>button {
        background: linear-gradient(135deg, var(--primary-color) 0%, var(--secondary-color) 100%);
        color: white;
        border: none;
        border-radius: 10px;
        padding: 0.75rem 2rem;
        font-weight: 600;
        font-size: 1.1rem;
        transition: all 0.3s ease;
        box-shadow: 0 4px 16px rgba(255, 107, 107, 0.3);
    }

    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(255, 107, 107, 0.5);
    }

    /* Sidebar Styling */
    section[data-testid="stSidebar"] {
        background: var(--card-bg);
        border-right: 2px solid rgba(78, 205, 196, 0.2);
    }

    /* Select Box & Slider */
    .stSelectbox, .stSlider {
        color: var(--text-primary);
    }

    /* Info Box */
    .info-box {
        background: rgba(78, 205, 196, 0.1);
        border-left: 4px solid var(--secondary-color);
        padding: 1rem;
        border-radius: 5px;
        margin: 1rem 0;
    }

    .warning-box {
        background: rgba(255, 230, 109, 0.1);
        border-left: 4px solid var(--accent-color);
        padding: 1rem;
        border-radius: 5px;
        margin: 1rem 0;
        color: var(--accent-color);
    }
</style>
""", unsafe_allow_html=True)

# --- CONFIGURATION API ---
# Fonction pour récupérer les clés API (compatible local .env ET Streamlit Cloud secrets)
def get_api_key(key_name, default=None):
    """
    Récupère une clé API depuis st.secrets (Streamlit Cloud) ou os.getenv (local .env)
    """
    try:
        # Priorité 1: Streamlit secrets (pour Streamlit Cloud)
        return st.secrets[key_name]
    except (KeyError, FileNotFoundError, AttributeError):
        # Priorité 2: Variable d'environnement (pour local avec .env)
        return os.getenv(key_name, default)

TMDB_API_KEY = get_api_key("TMDB_API_KEY", "8265bd1679663a7ea12ac168da84d2e8")
TMDB_IMAGE_BASE_URL = "https://image.tmdb.org/t/p/w500"

# Configuration des APIs d'IA disponibles
AI_PROVIDERS = {
    "⚡ Groq Llama 3.3 70B (Recommandé)": {
        "type": "groq",
        "api_key_env": "GROQ_API_KEY",
        "model": "llama-3.3-70b-versatile",
        "free": True,
        "description": "Ultra-rapide et performant - FONCTIONNE ✅"
    },
    "🚀 Groq Llama 3.1 8B (Rapide)": {
        "type": "groq",
        "api_key_env": "GROQ_API_KEY",
        "model": "llama-3.1-8b-instant",
        "free": True,
        "description": "Version plus rapide mais moins puissante"
    },
    "🎯 Groq Mixtral 8x7B": {
        "type": "groq",
        "api_key_env": "GROQ_API_KEY",
        "model": "mixtral-8x7b-32768",
        "free": True,
        "description": "Bon compromis vitesse/qualité"
    }
}

# --- CHARGEMENT DES DONNÉES ---
@st.cache_data
def load_data():
    """Charge les données des films avec gestion d'erreur."""
    if not os.path.exists('movies.csv'):
        st.error("❌ Le fichier 'movies.csv' n'a pas été trouvé.")
        st.stop()

    try:
        movies = pd.read_csv('movies.csv')
        # Charger les liens TMDb
        if os.path.exists('links.csv'):
            links = pd.read_csv('links.csv')
            movies = movies.merge(links[['movieId', 'tmdbId']], on='movieId', how='left')
        return movies
    except Exception as e:
        st.error(f"❌ Erreur : {e}")
        st.stop()

# --- FONCTION POUR LES POSTERS ---
@st.cache_data(show_spinner=False)
def get_movie_poster(tmdb_id):
    """Récupère l'affiche du film depuis TMDb."""
    if pd.isna(tmdb_id):
        return None

    try:
        tmdb_id = int(tmdb_id)
        url = f"https://api.themoviedb.org/3/movie/{tmdb_id}?api_key={TMDB_API_KEY}"
        response = requests.get(url, timeout=5)

        if response.status_code == 200:
            data = response.json()
            poster_path = data.get('poster_path')
            if poster_path:
                poster_url = f"{TMDB_IMAGE_BASE_URL}{poster_path}"
                img_response = requests.get(poster_url, timeout=5)
                if img_response.status_code == 200:
                    return Image.open(BytesIO(img_response.content))
    except Exception:
        pass

    return None

# --- MATRICE DE SIMILARITÉ ---
@st.cache_resource
def create_similarity_matrix(df):
    """Crée la matrice de similarité cosinus."""
    count_vectorizer = CountVectorizer(token_pattern=r'(?u)\b\w+\b', stop_words=None)
    count_matrix = count_vectorizer.fit_transform(df['genres'])
    return cosine_similarity(count_matrix)

# --- RECOMMANDATIONS ---
def get_recommendations(title, df, cosine_sim, num_recommendations=5):
    """Retourne les films recommandés."""
    try:
        idx = df[df['title'] == title].index[0]
    except IndexError:
        return None, "Film non trouvé."

    sim_scores = list(enumerate(cosine_sim[idx]))
    sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)
    sim_scores = sim_scores[1:num_recommendations+1]

    recommendations = []
    for i, score in sim_scores:
        rec_data = {
            'title': df.iloc[i]['title'],
            'genres': df.iloc[i]['genres'],
            'similarity': score * 100
        }
        if 'tmdbId' in df.columns:
            rec_data['tmdbId'] = df.iloc[i]['tmdbId']
        recommendations.append(rec_data)

    return pd.DataFrame(recommendations), None

# --- ASSISTANT IA ---
def init_ai_assistant(provider_name):
    """Initialise l'assistant IA."""
    provider = AI_PROVIDERS[provider_name]
    api_key = get_api_key(provider["api_key_env"])

    if not api_key or api_key.startswith("your_") or "demo" in api_key:
        return None, None, f"⚠️ Clé API manquante pour {provider_name}. Veuillez configurer les secrets Streamlit Cloud ou le fichier .env"

    try:
        if provider["type"] == "gemini":
            genai.configure(api_key=api_key)
            model = genai.GenerativeModel(provider["model"])
            return model, provider["type"], None

        elif provider["type"] == "groq":
            client = Groq(api_key=api_key)
            return client, provider["type"], None

        elif provider["type"] == "huggingface":
            return api_key, provider["type"], None

    except Exception as e:
        return None, None, f"❌ Erreur d'initialisation: {str(e)}"

    return None, None, "Provider non supporté"

def is_cinema_related(question):
    """Vérifie si la question est liée au cinéma."""
    # Mots-clés liés au cinéma
    cinema_keywords = [
        'film', 'movie', 'cinéma', 'cinema', 'série', 'series', 'acteur', 'actor',
        'réalisateur', 'réalisé', 'director', 'directed', 'genre', 'recommand', 'suggest', 'similari',
        'cosinus', 'algorithme', 'système', 'netflix', 'streaming', 'imdb',
        'scénario', 'histoire', 'plot', 'personnage', 'character', 'scène',
        'action', 'comédie', 'comedy', 'drame', 'drama', 'thriller', 'horreur',
        'horror', 'science-fiction', 'fantasy', 'animation', 'documentaire',
        'western', 'romance', 'musical', 'aventure', 'adventure', 'mystère',
        'oscar', 'award', 'festival', 'cannes', 'hollywood', 'bollywood',
        'batman', 'superman', 'marvel', 'disney', 'pixar', 'studio', 'production',
        'inception', 'interstellar', 'titanic', 'avatar', 'joker', 'matrix',
        'godfather', 'spielberg', 'tarantino', 'nolan', 'scorsese', 'kubrick'
    ]

    # Convertir en minuscules pour la comparaison
    question_lower = question.lower()

    # Vérifier si au moins un mot-clé est présent
    return any(keyword in question_lower for keyword in cinema_keywords)

def get_ai_response(model, provider_type, provider_config, question, context="", movies_df=None):
    """Obtient une réponse de l'assistant IA avec un contexte enrichi."""

    # Vérification locale pour les questions hors sujet
    if not is_cinema_related(question):
        return "Désolé, je suis spécialisé uniquement dans le cinéma et les recommandations de films. Je ne peux pas répondre à des questions sur d'autres sujets. Posez-moi des questions sur les films, les séries, les acteurs, ou le système de recommandation! 🎬"

    # Créer un contexte enrichi pour l'assistant
    enriched_context = f"""Tu es CinéMatch Assistant, un expert EXCLUSIVEMENT spécialisé en cinéma et systèmes de recommandation de films.

⚠️ RÈGLE ABSOLUE: Tu dois REFUSER POLIMENT de répondre à toute question qui n'est PAS liée au cinéma, aux films, aux séries, ou au système de recommandation.

CONTEXTE DE LA BASE DE DONNÉES:
- Nombre total de films: {len(movies_df) if movies_df is not None else 'N/A'}
- Système de recommandation: Filtrage basé sur le contenu (Content-Based Filtering)
- Algorithme: Similarité cosinus sur les genres de films
- Source des données: MovieLens

{context}

INSTRUCTIONS STRICTES:
1. Réponds TOUJOURS en français
2. Sois concis mais informatif (2-4 phrases maximum)
3. UNIQUEMENT pour les questions sur:
   - Les films, séries, acteurs, réalisateurs, genres cinématographiques
   - Le fonctionnement du système de recommandation
   - La similarité cosinus et les algorithmes de recommandation
   - L'histoire du cinéma, critiques de films
4. Si la question N'EST PAS sur le cinéma, réponds EXACTEMENT:
   "Désolé, je suis spécialisé uniquement dans le cinéma et les recommandations de films. Je ne peux pas répondre à des questions sur d'autres sujets. Posez-moi des questions sur les films! 🎬"
5. Sois passionné et enthousiaste quand tu parles de cinéma!
6. Suggère toujours des films pertinents quand c'est possible

EXEMPLES DE QUESTIONS ACCEPTABLES:
✅ "Comment fonctionne la similarité cosinus?"
✅ "Recommande-moi des films d'horreur"
✅ "Qui a réalisé Inception?"
✅ "Quelle est la différence entre thriller et suspense?"

EXEMPLES DE QUESTIONS À REFUSER:
❌ "Quelle est la capitale de la France?"
❌ "Comment faire une recette de gâteau?"
❌ "Quel temps fait-il?"
❌ "Aide-moi avec mes devoirs de maths"

Question de l'utilisateur: {question}"""

    try:
        if provider_type == "gemini":
            response = model.generate_content(enriched_context)
            return response.text

        elif provider_type == "groq":
            chat_completion = model.chat.completions.create(
                messages=[
                    {
                        "role": "system",
                        "content": "Tu es CinéMatch Assistant, un expert EXCLUSIVEMENT spécialisé en cinéma et recommandations de films. Tu REFUSES POLIMENT toute question non liée au cinéma. Tu réponds toujours en français de manière concise et passionnée."
                    },
                    {
                        "role": "user",
                        "content": enriched_context
                    }
                ],
                model=provider_config["model"],
                temperature=0.7,
                max_tokens=500
            )
            return chat_completion.choices[0].message.content

        elif provider_type == "huggingface":
            # Hugging Face Inference API
            API_URL = f"https://api-inference.huggingface.co/models/{provider_config['model']}"
            headers = {"Authorization": f"Bearer {model}"}

            payload = {
                "inputs": enriched_context,
                "parameters": {
                    "max_new_tokens": 400,
                    "temperature": 0.7,
                    "return_full_text": False
                }
            }

            response = requests.post(API_URL, headers=headers, json=payload, timeout=30)
            if response.status_code == 200:
                result = response.json()
                if isinstance(result, list) and len(result) > 0:
                    return result[0].get('generated_text', 'Désolé, je n\'ai pas pu générer une réponse.')
            else:
                return f"Erreur API Hugging Face: {response.status_code}"

    except Exception as e:
        return f"Désolé, une erreur s'est produite: {str(e)[:100]}"

    return "Assistant non disponible."

# --- INTERFACE PRINCIPALE ---
def main():
    # Header
    st.markdown("""
    <div class="app-header">
        <h1>🎬 CinéMatch</h1>
        <p>Découvrez vos prochains films préférés grâce à l'IA</p>
    </div>
    """, unsafe_allow_html=True)

    # Chargement des données
    movies_df = load_data()
    cosine_sim = create_similarity_matrix(movies_df)

    # --- SIDEBAR ---
    with st.sidebar:
        st.markdown("### ⚙️ Paramètres")

        # Nombre de recommandations
        num_recommendations = st.slider(
            "Nombre de recommandations",
            min_value=3,
            max_value=12,
            value=6,
            step=1
        )

        # Afficher les posters
        show_posters = st.checkbox("Afficher les affiches", value=True)

        st.markdown("---")

        # Sélection de l'API IA
        st.markdown("### 🤖 Assistant IA")
        ai_provider = st.selectbox(
            "Moteur IA",
            list(AI_PROVIDERS.keys()),
            index=0
        )

        # Afficher info sur l'API
        provider_info = AI_PROVIDERS[ai_provider]
        if provider_info["free"]:
            st.markdown(f'<div class="info-box">✅ API gratuite<br/><small>{provider_info["description"]}</small></div>', unsafe_allow_html=True)

        st.markdown("---")

        # Stats
        st.markdown("### 📊 Statistiques")
        st.metric("Films disponibles", f"{len(movies_df):,}")
        genres_count = len(set([g for genres in movies_df['genres'] for g in genres.split('|')]))
        st.metric("Genres uniques", genres_count)

    # --- SECTION PRINCIPALE ---
    # Sélection du film
    col1, col2 = st.columns([3, 1])

    with col1:
        selected_movie = st.selectbox(
            "🎥 Choisissez un film que vous avez aimé",
            movies_df['title'].tolist(),
            index=0
        )

        # Afficher les genres
        if selected_movie:
            selected_genres = movies_df[movies_df['title'] == selected_movie]['genres'].values[0]
            st.caption(f"📁 **Genres:** {selected_genres.replace('|', ' • ')}")

    with col2:
        st.markdown("<br>", unsafe_allow_html=True)
        recommend_button = st.button("🎯 Obtenir des recommandations", width="stretch")

    # --- RECOMMANDATIONS ---
    if recommend_button:
        with st.spinner('🔄 Analyse en cours...'):
            recommendations_df, error = get_recommendations(
                selected_movie,
                movies_df,
                cosine_sim,
                num_recommendations
            )

            if error:
                st.error(error)
            else:
                st.success(f"✨ {len(recommendations_df)} films trouvés pour vous!")

                # Affichage responsive des recommandations
                if show_posters:
                    # Grille responsive: 3 colonnes sur desktop
                    cols = st.columns(3)
                    for idx, row in recommendations_df.iterrows():
                        col_idx = idx % 3
                        with cols[col_idx]:
                            # Récupérer le poster
                            poster = None
                            if 'tmdbId' in row:
                                poster = get_movie_poster(row['tmdbId'])

                            # Affichage dans une carte
                            st.markdown('<div class="poster-container">', unsafe_allow_html=True)
                            if poster:
                                st.image(poster, width="stretch")
                            else:
                                st.markdown('<div class="poster-placeholder">🎬</div>', unsafe_allow_html=True)
                            st.markdown('</div>', unsafe_allow_html=True)

                            # Info du film
                            st.markdown(f"""
                            <div class="movie-card">
                                <div class="movie-title">#{idx+1} {row['title']}</div>
                                <div class="movie-genres">📁 {row['genres'].replace('|', ' • ')}</div>
                                <span class="similarity-badge">✨ {row['similarity']:.1f}% Match</span>
                            </div>
                            """, unsafe_allow_html=True)
                else:
                    # Affichage liste sans posters
                    for idx, row in recommendations_df.iterrows():
                        st.markdown(f"""
                        <div class="movie-card">
                            <div class="movie-title">#{idx+1} {row['title']}</div>
                            <div class="movie-genres">📁 {row['genres'].replace('|', ' • ')}</div>
                            <span class="similarity-badge">✨ {row['similarity']:.1f}% Match</span>
                        </div>
                        """, unsafe_allow_html=True)

    # --- ASSISTANT IA ---
    st.markdown("---")
    st.markdown("## 💬 Discutez avec l'Assistant Cinéma")

    # Initialiser l'historique de chat dans session_state
    if 'chat_history' not in st.session_state:
        st.session_state.chat_history = []

    # Initialiser le modèle IA
    if 'ai_model' not in st.session_state or st.session_state.get('current_provider') != ai_provider:
        model, provider_type, error = init_ai_assistant(ai_provider)

        if error:
            st.warning(error)
            st.markdown("""
            <div class="warning-box">
                📝 <strong>Comment obtenir une clé API gratuite:</strong><br/>
                • <strong>Google Gemini:</strong> <a href="https://makersuite.google.com/app/apikey" target="_blank">makersuite.google.com</a><br/>
                • <strong>Groq:</strong> <a href="https://console.groq.com/keys" target="_blank">console.groq.com</a><br/>
                • <strong>Hugging Face:</strong> <a href="https://huggingface.co/settings/tokens" target="_blank">huggingface.co/settings/tokens</a>
            </div>
            """, unsafe_allow_html=True)
            st.session_state.ai_model = None
            st.session_state.provider_type = None
        else:
            st.session_state.ai_model = model
            st.session_state.provider_type = provider_type
            st.session_state.current_provider = ai_provider

    # Zone de chat
    chat_container = st.container()

    with chat_container:
        # Afficher l'historique
        for message in st.session_state.chat_history:
            if message['role'] == 'user':
                st.markdown(f"""
                <div class="chat-message user-message">
                    <strong>Vous:</strong> {message['content']}
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown(f"""
                <div class="chat-message assistant-message">
                    <strong>🤖 Assistant:</strong> {message['content']}
                </div>
                """, unsafe_allow_html=True)

    # Input utilisateur avec support Enter et Envoyer
    with st.form(key="chat_form", clear_on_submit=True):
        col1, col2 = st.columns([6, 1])

        with col1:
            user_question = st.text_input(
                "Question",
                placeholder="Ex: Comment fonctionne ce système? Recommande-moi des films d'action! (Appuyez sur Enter ↵)",
                label_visibility="collapsed",
                key="question_input"
            )

        with col2:
            # Désactiver le bouton si le champ est vide
            submit_button = st.form_submit_button(
                "📤 Envoyer",
                disabled=not st.session_state.get('ai_model'),
                help="Posez une question sur le cinéma" if st.session_state.get('ai_model') else "⚠️ Aucune API IA configurée"
            )

    # Bouton effacer en dehors du form
    if st.session_state.chat_history:
        if st.button("🗑️ Effacer la conversation"):
            st.session_state.chat_history = []
            st.rerun()

    # Traiter la question (soumise par Enter ou bouton)
    if submit_button and user_question and st.session_state.get('ai_model'):
        # Ajouter la question à l'historique
        st.session_state.chat_history.append({
            'role': 'user',
            'content': user_question
        })

        # Préparer le contexte enrichi
        context = f"Film actuellement sélectionné: {selected_movie}. "

        # Obtenir la réponse
        with st.spinner('🤔 L\'assistant réfléchit...'):
            response = get_ai_response(
                st.session_state.ai_model,
                st.session_state.provider_type,
                AI_PROVIDERS[ai_provider],
                user_question,
                context,
                movies_df
            )

        # Ajouter la réponse à l'historique
        st.session_state.chat_history.append({
            'role': 'assistant',
            'content': response
        })

        # Rerun pour afficher
        st.rerun()

    # Footer
    st.markdown("---")
    st.markdown("""
    <div style='text-align: center; color: var(--text-secondary); padding: 2rem;'>
        <p>Propulsé par l'algorithme de similarité cosinus et l'IA générative</p>
        <p>🎬 CinéMatch © 2025 | Données: MovieLens | Posters: TMDb</p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
