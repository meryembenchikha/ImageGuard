# ImageGuard – Détection du plagiat et des images générées par l’IA

## 1. Présentation du projet

**ImageGuard** est une application intelligente développée en Python permettant d'analyser des images afin de :

- Détecter les images similaires ou potentiellement plagiées à partir d'une base locale d'images de référence.
- Identifier si une image est susceptible d'être réelle ou générée par une intelligence artificielle.

L'application propose une interface interactive permettant à l'utilisateur de charger une image et de consulter les résultats de son analyse.

## 2. Objectifs

Les principaux objectifs du projet sont :

- Concevoir une application simple de détection de similarité entre images.
- Identifier les copies d'images ayant subi certaines modifications.
- Intégrer un modèle pré-entraîné pour la détection des images générées par l'IA.
- Proposer une interface utilisateur intuitive.
- Évaluer le fonctionnement des deux modules à travers des images de test.

## 3. Architecture générale

Le projet est organisé autour de deux modules indépendants.

### 3.1. Module de détection du plagiat

Ce module compare une image importée avec les images présentes dans une base de référence locale.

La méthode utilisée est le **Perceptual Hashing (pHash)**.

Principe de fonctionnement :

1. L'utilisateur importe une image.
2. Le système calcule son empreinte perceptuelle.
3. Il compare cette empreinte avec celles des images de référence.
4. Il calcule une distance entre les empreintes.
5. Il affiche les images présentant une similarité suffisante.

Le système utilise notamment la distance de Hamming pour comparer les empreintes.

### 3.2. Module de détection des images générées par l'IA

Ce module utilise un modèle de classification pré-entraîné pour analyser une image et estimer si elle est :

- Réelle (Real).
- Générée par une intelligence artificielle (AI-generated).

Le modèle utilisé dans la version initiale est :

`capcheck/ai-human-generated-image-detection`

Le modèle est chargé à travers les bibliothèques Hugging Face Transformers et PyTorch.

**Remarque :** le résultat représente une prédiction du modèle et ne constitue pas une preuve définitive de l'origine d'une image.

## 4. Technologies utilisées

| Technologie | Utilisation |
|---|---|
| Python | Langage principal |
| Streamlit | Interface utilisateur |
| Pillow | Traitement des images |
| ImageHash | Calcul des empreintes pHash |
| NumPy | Manipulation des données numériques |
| OpenCV | Extensions possibles pour la comparaison avancée |
| Transformers | Chargement du modèle de classification |
| PyTorch | Exécution du modèle d'IA |

## 5. Structure du projet

```text
ImageGuard/
│
├── app.py
├── generate_dataset.py
├── requirements.txt
├── README.md
│
├── plagiarism/
│   └── phash_detector.py
│
├── ai_detection/
│   └── classifier.py
│
├── database/
│   └── images/
│       ├── img_01.jpg
│       ├── img_02.jpg
│       ├── img_03.jpg
│       ├── img_04.jpg
│       └── img_05.jpg
│
└── test_queries/
    ├── query_1_img_01.jpg
    ├── query_2_img_02.jpg
    ├── query_3_img_03.jpg
    ├── query_4_img_04.jpg
    └── query_5_img_05.jpg
```

## 6. Installation

### Prérequis

- Python 3.10 ou version ultérieure compatible avec les dépendances.
- pip.
- Une connexion Internet lors du premier téléchargement du modèle d'IA.

### Étape 1 : Cloner le projet

```bash
git clone URL_DU_DEPOT_GITHUB
cd ImageGuard
```

### Étape 2 : Créer un environnement virtuel

Sous Windows :

```powershell
python -m venv .venv
.venv\Scripts\activate
```

### Étape 3 : Installer les dépendances

```bash
pip install -r requirements.txt
```

### Étape 4 : Générer les images de test

```bash
python generate_dataset.py
```

Cette commande génère :

- 5 images originales dans `database/images/`.
- 5 images modifiées dans `test_queries/`.

### Étape 5 : Lancer l'application

```bash
streamlit run app.py
```

L'application sera accessible dans le navigateur à l'adresse locale affichée par Streamlit.

## 7. Génération du dataset de test

Le fichier `generate_dataset.py` permet de créer automatiquement un petit dataset synthétique pour tester le module de détection du plagiat.

Chaque image originale subit une transformation différente :

| Image | Transformation |
|---|---|
| Image 1 | Recadrage et redimensionnement |
| Image 2 | Rotation et modification du contraste |
| Image 3 | Retournement horizontal |
| Image 4 | Flou et modification de la luminosité |
| Image 5 | Ajout d'un filigrane et de bruit |

Les images modifiées sont ensuite comparées avec les images originales correspondantes.

**Important :** ce dataset sert uniquement aux tests fonctionnels. Il ne représente pas un dataset photographique réel et ne permet pas d'évaluer scientifiquement la détection des images générées par l'IA.

## 8. Utilisation de l'application

### Module 1 : Détection du plagiat

1. Ouvrir ImageGuard.
2. Sélectionner le module de détection du plagiat.
3. Importer une image depuis le dossier `test_queries/`.
4. Lancer la comparaison.
5. Examiner les images similaires détectées dans la base de référence.

### Module 2 : Détection des images générées par l'IA

1. Sélectionner le module de détection IA.
2. Importer une image.
3. Lancer l'analyse.
4. Consulter la classe prédite par le modèle et le score affiché, si disponible.

## 9. Scénarios de test

| Scénario | Résultat attendu |
|---|---|
| Image originale identique à une référence | Similarité élevée |
| Image légèrement modifiée | Similarité potentiellement détectée |
| Image sans correspondance dans la base | Absence de correspondance significative |
| Photographie réelle | Prédiction « Real » attendue |
| Image générée par IA | Prédiction « AI-generated » attendue |

Les résultats réels peuvent varier selon les transformations appliquées et les performances du modèle.

## 10. Limites du système

- La détection du plagiat dépend du contenu de la base locale : l'application ne recherche pas automatiquement toutes les images disponibles sur Internet.
- Le pHash peut être moins performant face aux modifications importantes telles que les recadrages sévères, les rotations ou les transformations géométriques.
- Le modèle de détection IA peut produire des faux positifs et des faux négatifs.
- Les résultats dépendent de la qualité des images et des caractéristiques des données utilisées pour entraîner le modèle.
- Une prédiction ne constitue pas une preuve absolue de plagiat ou d'origine artificielle.

## 11. Perspectives d'amélioration

Plusieurs extensions peuvent être envisagées :

- Intégrer ORB ou des embeddings profonds pour améliorer la recherche de similarité.
- Augmenter la taille et la diversité de la base de référence.
- Ajouter une base de données pour gérer les images.
- Évaluer les performances avec des métriques telles que la précision, le rappel, le F1-score et la matrice de confusion.
- Comparer plusieurs modèles de détection d'images générées par IA.
- Ajouter un historique des analyses et une visualisation détaillée des résultats.

## 12. Auteurs et contexte académique

Projet académique réalisé dans le cadre des travaux du Master de Recherche en Systèmes Pervasifs Intelligents (SPI).

**Nom du projet :** ImageGuard

**Année universitaire :** 2026–2027

---

**Note :** ImageGuard est un prototype académique destiné à l'expérimentation et à l'évaluation de méthodes de détection. Ses résultats doivent être interprétés comme des indications et non comme des décisions définitives.
