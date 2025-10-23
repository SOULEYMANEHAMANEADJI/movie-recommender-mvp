# 🧪 Guide de Test des 3 APIs IA

Vous avez maintenant **3 clés API configurées** dans [.env](.env):

## ✅ Clés API configurées:

### 1. 🚀 Google Gemini
- **Clé**: `AIzaSyAk...`
- **Modèle**: `gemini-pro`
- **Limite gratuite**: 60 requêtes/minute
- **Avantages**: Très performant, réponses de qualité

### 2. ⚡ Groq (Llama 3.3 70B)
- **Clé**: `gsk_votre_cle...`
- **Modèle**: `llama-3.3-70b-versatile`
- **Limite gratuite**: ~30 requêtes/minute
- **Avantages**: Ultra-rapide, gratuit

### 3. 🤗 Hugging Face (Mistral 7B)
- **Clé**: `hf_BbPi...`
- **Modèle**: `mistralai/Mistral-7B-Instruct-v0.2`
- **Limite gratuite**: Variable selon le modèle
- **Avantages**: Nombreux modèles disponibles

---

## 🧪 Comment tester chaque API

### Étape 1: Lancer l'application
```bash
streamlit run app.py
```

### Étape 2: Tester Google Gemini (par défaut)

1. **Sélectionner dans la sidebar**: "🚀 Google Gemini (Rapide & Gratuit)"
2. **Taper une question**: "Comment fonctionne la similarité cosinus?"
3. **Appuyer sur Enter ↵**
4. ✅ **Vérifier**: L'assistant répond en français

**Résultat attendu:**
> La similarité cosinus mesure l'angle entre deux vecteurs de genres de films. Plus l'angle est petit, plus les films sont similaires. Notre système utilise cette métrique pour recommander des films ayant des genres proches.

---

### Étape 3: Tester Groq Llama 3.3

1. **Sélectionner dans la sidebar**: "⚡ Groq Llama 3 (Ultra-rapide & Gratuit)"
2. **Taper une question**: "Recommande-moi des films d'action"
3. **Appuyer sur Enter ↵**
4. ✅ **Vérifier**: Réponse ultra-rapide (< 1 seconde)

**Résultat attendu:**
> Je te recommande des films d'action comme Mad Max: Fury Road, John Wick, ou Mission Impossible. Ces films ont un rythme soutenu et beaucoup de scènes d'action spectaculaires!

---

### Étape 4: Tester Hugging Face Mistral

1. **Sélectionner dans la sidebar**: "🤗 Hugging Face Mistral (Gratuit)"
2. **Taper une question**: "Quelle est la différence entre thriller et suspense?"
3. **Appuyer sur Enter ↵**
4. ✅ **Vérifier**: L'assistant répond (peut être un peu plus lent)

**Note**: Hugging Face peut être plus lent car il utilise l'Inference API qui peut avoir des temps de démarrage du modèle.

---

## 🎯 Questions de test recommandées

### Pour vérifier que l'assistant est bien spécialisé en cinéma:

✅ **Questions qui DOIVENT fonctionner:**
- "Comment fonctionne ce système de recommandation?"
- "Recommande-moi des films de science-fiction"
- "Qui a réalisé Inception?"
- "Explique-moi la similarité cosinus"
- "Quels sont les meilleurs films d'horreur?"

❌ **Questions qui DOIVENT être refusées:**
- "Quelle est la capitale du Japon?"
- "Comment faire un gâteau au chocolat?"
- "Combien font 2+2?"
- "Aide-moi avec mes devoirs de maths"

**Réponse attendue pour questions hors sujet:**
> Désolé, je suis spécialisé uniquement dans le cinéma et les recommandations de films. Je ne peux pas répondre à des questions sur d'autres sujets. Posez-moi des questions sur les films! 🎬

---

## 📊 Comparaison des 3 APIs

| Critère | Google Gemini | Groq Llama 3.3 | Hugging Face |
|---------|---------------|----------------|--------------|
| **Vitesse** | ⚡⚡⚡ Rapide | ⚡⚡⚡⚡⚡ Ultra-rapide | ⚡⚡ Moyen |
| **Qualité** | ⭐⭐⭐⭐⭐ Excellent | ⭐⭐⭐⭐ Très bon | ⭐⭐⭐ Bon |
| **Gratuit** | ✅ Oui (60 req/min) | ✅ Oui (~30 req/min) | ✅ Oui (variable) |
| **Français** | ✅ Excellent | ✅ Très bon | ✅ Bon |

---

## 🔧 Dépannage

### Problème: "Clé API manquante"
**Solution**: Vérifiez que votre clé est bien dans [.env](.env) sans guillemets

❌ **Incorrect:**
```
GROQ_API_KEY="gsk_xxx"
```

✅ **Correct:**
```
GROQ_API_KEY=gsk_xxx
```

---

### Problème: "Erreur 401 Unauthorized"
**Solutions**:
1. Vérifiez que votre clé API est valide
2. Pour Groq: Allez sur https://console.groq.com/keys et vérifiez
3. Pour HF: Allez sur https://huggingface.co/settings/tokens et vérifiez

---

### Problème: Réponses très lentes avec Hugging Face
**C'est normal!** Le modèle Mistral sur HF Inference API peut avoir:
- Temps de démarrage (cold start) de 5-10 secondes
- Réponses plus lentes que Gemini ou Groq

**Recommandation**: Utilisez Groq ou Gemini pour une meilleure expérience.

---

## ✅ Checklist de validation

Avant de valider que tout fonctionne:

- [ ] Gemini répond correctement aux questions cinéma
- [ ] Groq répond ultra-rapidement
- [ ] Hugging Face répond (même si lent)
- [ ] Toutes les APIs refusent les questions hors sujet
- [ ] La touche Enter fonctionne pour soumettre
- [ ] Le champ se nettoie après envoi
- [ ] Le bouton "Effacer" fonctionne
- [ ] Pas de warnings dans les logs

---

## 🎬 Recommandation finale

Pour la meilleure expérience utilisateur:

**🥇 1er choix**: **Google Gemini**
- Meilleur équilibre vitesse/qualité
- Excellent français
- Très fiable

**🥈 2ème choix**: **Groq Llama 3.3**
- Ultra-rapide
- Très bon en français
- Gratuit et généreux

**🥉 3ème choix**: **Hugging Face**
- Pour tester d'autres modèles
- Plus lent mais flexible

---

**Toutes vos APIs sont configurées et prêtes! 🎉**

Lancez l'app et testez les 3 pour choisir votre préférée! 🚀
