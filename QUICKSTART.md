# 🚀 Guide de Démarrage Rapide - CinéMatch

## Étape 1: Configuration de l'API IA (Important!)

Pour que l'assistant fonctionne, vous devez obtenir **au moins une** clé API gratuite:

### Option 1: Google Gemini (Recommandé) ⭐

C'est l'option la plus simple et performante:

1. Visitez: https://makersuite.google.com/app/apikey
2. Connectez-vous avec votre compte Google
3. Cliquez sur **"Create API Key"**
4. Copiez la clé générée

Ouvrez le fichier `.env` et remplacez:
```
GOOGLE_GEMINI_API_KEY=votre_clé_ici
```

### Option 2: Groq (Ultra-rapide)

1. Visitez: https://console.groq.com/keys
2. Créez un compte gratuit
3. Cliquez sur **"Create API Key"**
4. Copiez la clé

Ajoutez dans `.env`:
```
GROQ_API_KEY=votre_clé_ici
```

### Option 3: Hugging Face

1. Visitez: https://huggingface.co/settings/tokens
2. Créez un compte
3. Créez un **"New token"** (Read access)
4. Copiez le token

Ajoutez dans `.env`:
```
HUGGINGFACE_API_KEY=votre_token_ici
```

## Étape 2: Lancer l'application

```bash
streamlit run app.py
```

L'application s'ouvrira automatiquement dans votre navigateur!

## Étape 3: Utilisation

### Recommandations de films:
1. Sélectionnez un film que vous aimez
2. Ajustez le nombre de recommandations (3-12)
3. Activez/désactivez les affiches
4. Cliquez sur **"Obtenir des recommandations"**

### Assistant IA:
1. Sélectionnez votre moteur IA préféré dans la sidebar
2. Posez vos questions dans le champ de texte
3. Cliquez sur **"Envoyer"**

### Exemples de questions:
- "Comment fonctionne la similarité cosinus?"
- "Pourquoi ces films me sont recommandés?"
- "Recommande-moi des films d'horreur!"
- "Quelle est la différence entre action et thriller?"

## Troubleshooting

### L'assistant ne répond pas?
➡️ Vérifiez que vous avez bien configuré une clé API dans `.env`

### Les affiches ne s'affichent pas?
➡️ C'est normal pour certains films anciens. L'API TMDb n'a pas toutes les affiches.

### L'application est lente?
➡️ La première fois, le calcul de similarité prend du temps. Ensuite c'est rapide grâce au cache!

## Fonctionnalités

✅ Recommandations basées sur les genres
✅ 3 moteurs IA au choix
✅ Interface responsive (mobile/desktop)
✅ Affiches de films HD
✅ Design moderne avec animations
✅ Statistiques en temps réel

---

**Bon cinéma! 🍿**
