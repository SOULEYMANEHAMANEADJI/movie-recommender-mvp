"""
Script de test pour vérifier que l'assistant refuse les questions hors sujet
"""
import sys
import io

# Configurer l'encodage UTF-8 pour Windows
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

from app import is_cinema_related

# Tests de questions liées au cinéma (doivent retourner True)
cinema_questions = [
    "Comment fonctionne la similarité cosinus?",
    "Recommande-moi des films d'action",
    "Qui a réalisé Inception?",
    "Quelle est la différence entre thriller et suspense?",
    "Parle-moi de Marvel",
    "Quels sont les meilleurs films de science-fiction?",
    "Comment fonctionne le système de recommandation?",
    "Qu'est-ce qu'un bon scénario?",
    "Donne-moi des films d'horreur",
    "C'est quoi l'algorithme utilisé?"
]

# Tests de questions hors sujet (doivent retourner False)
non_cinema_questions = [
    "Quelle est la capitale de la France?",
    "Comment faire un gâteau au chocolat?",
    "Quel temps fait-il aujourd'hui?",
    "Aide-moi avec mes devoirs de maths",
    "Combien font 2+2?",
    "Où se trouve l'Everest?",
    "Comment apprendre le Python?",
    "Qu'est-ce que la photosynthèse?",
    "Donne-moi une recette de pâtes",
    "C'est quoi la capitale du Japon?"
]

print("=" * 60)
print("TEST DE L'ASSISTANT - VÉRIFICATION DES FILTRES")
print("=" * 60)

print("\n✅ QUESTIONS LIÉES AU CINÉMA (doivent passer):")
for q in cinema_questions:
    result = is_cinema_related(q)
    status = "✓" if result else "✗ ERREUR"
    print(f"{status} {q}")

print("\n❌ QUESTIONS HORS SUJET (doivent être refusées):")
for q in non_cinema_questions:
    result = is_cinema_related(q)
    status = "✗ ERREUR - ACCEPTÉE!" if result else "✓ Correctement refusée"
    print(f"{status} {q}")

print("\n" + "=" * 60)
print("TEST TERMINÉ")
print("=" * 60)
