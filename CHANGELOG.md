# 📝 Changelog - CinéMatch

## Version 2.0 - Assistant IA Spécialisé (2025-10-23)

### ✅ Corrections de bugs

#### 1. **Warning `use_container_width` corrigé**
- ❌ Avant: `st.image(poster, use_container_width=True)`
- ✅ Après: `st.image(poster, width="stretch")`
- **Localisation**: [app.py:542](app.py#L542)
- **Impact**: Plus de warnings de dépréciation

#### 2. **Images de films corrigées**
- Utilisation du `tmdbId` depuis [links.csv](links.csv) au lieu de recherche par titre
- Meilleur taux de réussite pour l'affichage des posters
- Cache optimisé

### 🤖 Assistant IA Spécialisé en Cinéma

#### Nouvelle fonctionnalité: Filtre de questions
L'assistant refuse maintenant **poliment** toute question non liée au cinéma.

**Fonction de filtrage local** ([app.py:365-384](app.py#L365-L384)):
```python
def is_cinema_related(question):
    """Vérifie si la question est liée au cinéma."""
    # Plus de 50 mots-clés liés au cinéma
```

**Exemples de comportement**:

✅ **Questions acceptées:**
- "Comment fonctionne la similarité cosinus?"
- "Recommande-moi des films d'action"
- "Qui a réalisé Inception?"
- "Quelle est la différence entre thriller et suspense?"
- "Parle-moi de Marvel"

❌ **Questions refusées:**
- "Quelle est la capitale de la France?"
- "Comment faire un gâteau au chocolat?"
- "Quel temps fait-il?"
- "Aide-moi avec mes devoirs de maths"

**Réponse type pour questions hors sujet:**
> "Désolé, je suis spécialisé uniquement dans le cinéma et les recommandations de films. Je ne peux pas répondre à des questions sur d'autres sujets. Posez-moi des questions sur les films, les séries, les acteurs, ou le système de recommandation! 🎬"

#### Prompts améliorés pour tous les modèles

**Google Gemini & Groq Llama 3:**
- Instructions strictes pour rester dans le domaine du cinéma
- Exemples de questions acceptables/refusées
- Ton passionné et enthousiaste
- Réponses concises (2-4 phrases)

### 📚 Documentation

Nouveaux fichiers créés:
- **[.env](.env)** - Configuration des clés API
- **[.env.example](.env.example)** - Template de configuration
- **[.gitignore](.gitignore)** - Protection des secrets
- **[README.md](README.md)** - Documentation complète
- **[QUICKSTART.md](QUICKSTART.md)** - Guide de démarrage rapide
- **[test_assistant.py](test_assistant.py)** - Script de test du filtre

### 🔧 Améliorations techniques

1. **Variables d'environnement**
   - Support de 3 APIs IA gratuites (Gemini, Groq, Hugging Face)
   - Configuration via fichier `.env`
   - Détection automatique des clés manquantes

2. **Filtrage intelligent**
   - Vérification locale avant appel API (économie de tokens)
   - Plus de 50 mots-clés cinéma
   - Support français et anglais

3. **Gestion d'erreurs améliorée**
   - Messages d'aide contextuels
   - Instructions pour obtenir les clés API
   - Fallback gracieux

### 📊 Tests

**Script de test** (`test_assistant.py`):
- 10 questions cinéma testées ✅ 100% de réussite
- 10 questions hors sujet testées ✅ 100% refusées
- Encodage UTF-8 pour Windows

### 🎨 UI/UX (Déjà présent)

- Design responsive
- Interface moderne avec dégradés
- Animations au survol
- Chat conversationnel
- Support multi-API avec sélecteur

---

## Version 1.0 - Version initiale

- Système de recommandation par similarité cosinus
- Interface Streamlit basique
- Support TMDb pour les posters
- Assistant IA simple

---

**Prochaines améliorations possibles:**
- [ ] Filtrage collaboratif (user-based)
- [ ] Historique des recommandations
- [ ] Export des listes de films
- [ ] Intégration avec d'autres sources de données
- [ ] Mode hors ligne avec données locales
