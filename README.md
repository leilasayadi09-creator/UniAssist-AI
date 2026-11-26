# 🎓 UniAssist AI

## 🌷 Présentation du projet

UniAssist AI est un assistant universitaire intelligent
basé sur le RAG (Retrieval-Augmented Generation).

Ce projet est réalisé dans le cadre d'un travail
universitaire de troisième année Mathématiques-Informatique
à la Faculté des Sciences de Tunis.

L'objectif est de faciliter l'accès aux informations
universitaires grâce à un chatbot intelligent capable
de consulter des documents et de générer des réponses
accompagnées de leurs sources.

## ✨ Fonctionnalités

- Interface conversationnelle moderne aux couleurs pastel.
- Recherche sémantique dans les documents universitaires.
- Génération de réponses avec Gemini.
- Affichage des références documentaires.
- Détection des questions hors sujet.
- Gestion de l'historique de conversation.
- Tableau de bord des statistiques.
- Comparaison des performances avant et après optimisation.

## 📚 Thématiques disponibles

- Inscriptions universitaires
- Examens et règlements
- Stages et PFE
- Attestations administratives
- Services étudiants

## 🛠️ Technologies utilisées

| Technologie | Utilisation |
|---|---|
| Python | Langage de programmation |
| Streamlit | Interface web |
| Gemini | Modèle de langage |
| Sentence Transformers | Embeddings |
| ChromaDB | Base vectorielle |
| LangChain | Segmentation des documents |
| PyPDF | Extraction du texte |
| Pandas | Analyse des résultats |
| Plotly | Graphiques interactifs |
| Python-dotenv | Gestion de la clé API |

## 🧠 Architecture du système RAG

1. Extraction du texte des documents PDF.
2. Nettoyage des textes.
3. Segmentation en chunks.
4. Transformation des chunks en embeddings.
5. Stockage des vecteurs dans ChromaDB.
6. Recherche des passages pertinents.
7. Transmission du contexte documentaire à Gemini.
8. Génération d'une réponse avec ses sources.

## 📁 Organisation du projet

- app.py : interface principale
- indexation.py : lecture et segmentation des PDF
- embeddings.py : création des embeddings
- base_vectorielle.py : construction de ChromaDB
- recherche.py : recherche sémantique
- rag.py : génération des réponses
- evaluation.py : exécution des tests
- statistiques.py : tableau de bord
- test_gemini.py : test de connexion à Gemini
- documents/ : base documentaire
- tests/ : questions et résultats
- requirements.txt : dépendances Python
- .env.example : exemple de configuration
- .gitignore : fichiers exclus de GitHub

## 🚀 Installation

Cloner ou télécharger le dépôt GitHub.

Créer un environnement virtuel :

```bash
python -m venv venv
```

Activer l'environnement sous Windows :

```powershell
.\venv\Scripts\Activate.ps1
```

Installer les bibliothèques :

```bash
python -m pip install -r requirements.txt
```

## 🔑 Configuration de Gemini

Créer une clé API sur Google AI Studio :

https://aistudio.google.com/apikey

Copier le fichier .env.example vers un fichier .env.

Ajouter sa propre clé API :

```text
GEMINI_API_KEY=votre_cle_api
```

Ne jamais publier la clé API sur GitHub.

## ▶️ Lancement de l'application

Construire la base vectorielle :

```bash
python base_vectorielle.py
```

Lancer l'application :

```bash
python -m streamlit run app.py
```

Accéder à l'application :

http://localhost:8501

## 📊 Évaluation des performances

Le système a été évalué sur 20 questions.

| Indicateur | Version 1 | Version 2 |
|---|---:|---:|
| Réponses correctes | 3 | 9 |
| Réponses partiellement correctes | 6 | 2 |
| Réponses incorrectes | 0 | 0 |
| Sans réponse | 11 | 9 |
| Refus injustifiés | 4 | 1 |
| Temps moyen | 0,81 s | 2,64 s |

Le taux de réponses correctes est passé de 15 % à 45 %.

Le taux de comportements entièrement satisfaisants,
incluant les refus justifiés, est passé de 50 % à 85 %.

## 🔧 Optimisation du RAG

| Paramètre | Version 1 | Version 2 |
|---|---:|---:|
| Taille des chunks | 500 | 1000 |
| Chevauchement | 100 | 150 |
| Nombre de chunks | 18 | 8 |
| Passages recherchés | 3 | 5 |
| Contrôle des références | Non | Oui |

## ⚠️ Limites du projet

- Base documentaire limitée.
- Certains documents sont fictifs.
- Dépendance à la disponibilité de l'API Gemini.
- Possibilité de réponses incomplètes.
- Évaluation manuelle sur 20 questions.
- Les mêmes questions ont servi à l'optimisation
  et à la comparaison des performances.

UniAssist AI est un prototype pédagogique non officiel.

## 👩‍💻 Réalisé par

- Nom et prénom : Sayadi Leila
- Nom et prénom : Balti Chahd
- Nom et prénom : Akermi Amine

**Établissement :** Faculté des Sciences de Tunis

**Filière :** 3ème année Mathématiques-Informatique

**Année universitaire :** 2026-2027

---

🌷 UniAssist AI — Your Campus Companion