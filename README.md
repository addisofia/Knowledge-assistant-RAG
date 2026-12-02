Knowledge Assistant RAG

Assistant intelligent de gestion et d'exploitation des connaissances d'entreprise

1. Présentation du projet

Conception et  développement d'un assistant intelligent destiné à faciliter l'accès aux connaissances internes d'une entreprise.

Basé sur une architecture Retrieval-Augmented Generation (RAG), cet assistant permettra d'interroger une base documentaire interne et de générer des réponses contextualisées à partir des informations extraites des documents de référence.

Le premier cas d'usage concerne le support informatique : systèmes Linux et Windows, réseaux, infrastructures IT, procédures techniques et résolution d'incidents.

2. Problématique métier

Dans les entreprises, les équipes informatiques doivent régulièrement rechercher des informations dans différentes sources documentaires pour résoudre des incidents et répondre aux demandes des utilisateurs.

Cette recherche peut être longue, dispersée et dépendante de l'expérience des collaborateurs.

Le projet vise à centraliser ces connaissances et à faciliter leur exploitation grâce à l'intelligence artificielle générative.

3. Objectifs du projet

Centraliser la documentation technique et les connaissances internes.

Faciliter la recherche d'informations et la résolution des incidents IT.

Réduire le temps consacré à la recherche documentaire.

Générer des réponses contextualisées à partir des documents internes.

Fournir les références des documents utilisés pour justifier les réponses.

Concevoir une architecture évolutive et maintenable.

4. Architecture fonctionnelle cible

L'architecture RAG envisagée repose sur deux processus complémentaires.

4.1. Pipeline d'ingestion documentaire

    Collecte et chargement des documents.

    Extraction et nettoyage du contenu textuel.

    Découpage des documents en segments (chunking).

    Génération des représentations vectorielles (embeddings).

    Stockage des vecteurs et métadonnées dans une base vectorielle.

4.2. Pipeline de recherche et de génération

    Réception de la question utilisateur.

    Transformation de la question en embedding.

    Recherche des passages documentaires pertinents.

    Construction du contexte à transmettre au LLM.

    Génération d'une réponse contextualisée.

    Présentation de la réponse avec les sources documentaires.

5. Phases de développement et jalons

Le projet est organisé en plusieurs phases progressives. Chaque milestone correspond à un objectif technique et à des livrables identifiables.

Jalon	 Objectif	Livrable (critère de fin)
M0 — Setup et architecture	Structure du projet, environnement Python, configuration, Ruff, Mypy, Pytest et CI GitHub Actions.
M1. Cadrage et ingestion	Définition du cas d'usage, constitution du corpus PDF, extraction du texte, modèle Document, pipeline d'ingestion et tests.
M2 — Chunking et métadonnées,Découper les documents en passages pertinents et enrichir chaque passage avec ses métadonnées.
M3 — Embeddings et Qdrant. Transformer les passages en vecteurs et les stocker dans une base vectorielle.
M4 — Retrieval Retrouver les passages les plus pertinents pour chaque question.
M5 — Génération des réponsesConnecter un LLM au contexte récupéré pour produire des réponses fiables et sourcées.
M6 — Évaluation,Mesurer la qualité de la recherche et des réponses avec un jeu de questions de référence.
M7 — API et interface	Développer une API FastAPI, une interface Streamlit et la conteneurisation Docker
M8 — Sécurité et observabilité	Gérer les secrets, les injections de prompt, les logs, les performances et les coûts.
M9 — Déploiement et CI/CD Déployer sur AWS, automatiser les pipelines et finaliser la documentation technique


6. Stack technologique prévisionnel

Les technologies suivantes sont envisagées pour la réalisation du projet.
langage : Python 3.12 
orchestration : LangChain 
embeddings : Sentences Transformers  
Base vectoriel: Qdrant  
 LLM Local : Ollam QWEN  
 Backend : FastAPI  Frontend : Streamlit 
 Tests : Pytest  versionning : Git GitHub   
 conteneurisation : Docker   CI/CD GitHub actions 

7. Structure du projet

Le projet adopte une organisation Python basée sur le répertoire src/, afin de séparer le code applicatif des tests et de la configuration.

knowledge-assistant-rag/
├── src/
│   └── knowledge_assistant_rag/
│       ├── __init__.py
│       ├── config.py
│       └── schema.py
├── tests/
│   └── test_smoke.py
├── .gitignore
├── pyproject.toml
├── uv.lock
└── README.md

M0 — Setup et architecture

Objectif : Mettre en place un environnement de développement Python reproductible, une structure de projet maintenable et un pipeline de vérification automatique de la qualité du code.

Réalisations

Mise en place d'une structure de projet Python basée sur src/.

Initialisation et gestion du projet avec uv.

Configuration d'un environnement Python 3.12.6.

Gestion des dépendances et verrouillage des versions avec pyproject.toml et uv.lock.

Mise en place des outils de qualité et de vérification du code :

Ruff : linting et formatage.

Mypy : vérification statique des types.

Pytest : framework de tests.

Création d'un premier test de validation du projet.

Mise en place d'une pipeline CI avec GitHub Actions pour automatiser :

le linting ;

la vérification du formatage ;

le contrôle des types ;

l'exécution des tests.

Stack technique

Python 3.12 · uv · Ruff · Mypy · Pytest · Git · GitHub Actions

Statut

M0 — Setup et architecture : terminé.

M1 — Cadrage et ingestion des documents  Terminé

Un assistant intelligent de support IT pour une entreprise.

Objectif : définir le périmètre fonctionnel du Knowledge Assistant et mettre en place un pipeline d'ingestion permettant d'extraire et de structurer le contenu des documents PDF.

Travaux réalisés :

Définition du cas d'usage : assistant de support informatique pour les environnements d'entreprise.

Définition du périmètre technique : Docker, Linux et réseau.

Constitution d'un premier corpus documentaire de 3 fichiers PDF.

Implémentation de la découverte récursive des fichiers dans le répertoire data/raw/.

Filtrage des fichiers PDF.

Extraction du texte page par page avec PyMuPDF.

Création d'un modèle de données commun Document avec dataclass.

Agrégation des documents extraits et orchestration du pipeline d'ingestion.

Mise en place de tests automatisés avec Pytest.

Création d'un script d'exécution reproductible : scripts/ingest.py.

Architecture réalisée :

data/raw/
    ├── Docker/
    ├── linux/
    └── network/

scripts/
    └── ingest.py

src/knowledge_assistant_rag/
    ├── ingestion/
    │   ├── pdf_loader.py
    │   └── pipeline.py
    └── schema.py

tests/
    └── unit/
        └── ingestion/

Résultat obtenu :

Pipeline d'ingestion PDF opérationnel.

Extraction de 35 documents (pages PDF contenant du texte) à partir du corpus initial.

Tests automatisés validés.

Vérifications de qualité du code avec Ruff et Mypy.

Technologies : Python 3.12, PyMuPDF, Pytest, Ruff, Mypy, uv.

Prochain milestone : M2 — Chunking et métadonnées.