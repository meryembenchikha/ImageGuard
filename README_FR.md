# ImageGuard — prototype académique

Application Streamlit en Python avec deux modules séparés :

1. **Similarité / plagiat d'images** : comparaison pHash avec une base locale.
2. **Détection d'images générées par IA** : classification avec un modèle pré-entraîné Hugging Face.

## Prérequis

- Python 3.10 à 3.12 recommandé.
- Connexion Internet au premier lancement pour installer les bibliothèques et télécharger le modèle IA.
- 4 Go de RAM minimum recommandés pour tester le classificateur ; davantage peut être nécessaire selon la machine.

## Windows

1. Extraire le ZIP.
2. Installer Python depuis https://www.python.org/downloads/ (cocher "Add Python to PATH").
3. Double-cliquer sur `run_windows.bat`.
4. Attendre l'installation. Le navigateur ouvrira l'application Streamlit.

## Linux / macOS

Dans un terminal, depuis le dossier extrait :

```bash
chmod +x run_linux_mac.sh
./run_linux_mac.sh
```

## Utiliser le module plagiat

1. Ajouter des images de référence dans `database/images/`.
2. Ouvrir l'application.
3. Importer l'image à vérifier.
4. Cliquer sur « Comparer avec la base d'images ».

Le résultat signifie « image visuellement proche d'une image de la base », et non preuve juridique de plagiat. pHash fonctionne surtout pour les quasi-doublons et les modifications modérées. Il peut manquer des recadrages importants ou des transformations fortes.

## Utiliser le module IA

1. Importer une image.
2. Cliquer sur « Analyser : réelle ou générée par IA ».
3. Au premier lancement, le modèle est téléchargé depuis Hugging Face.

Le classificateur est probabiliste. Il peut se tromper, notamment sur les images retouchées, compressées, artistiques ou issues de générateurs récents. Ne pas présenter son score comme une certitude.

## Licence et attribution

Le code d'assemblage de ce prototype est fourni sous MIT (voir `LICENSE`).
La bibliothèque ImageHash et le modèle Hugging Face ont leurs propres licences et conditions. Vérifier leurs fiches officielles avant toute redistribution ou utilisation commerciale :

- ImageHash : https://github.com/JohannesBuchner/imagehash
- Modèle : https://huggingface.co/capcheck/ai-human-generated-image-detection

Ce ZIP ne contient pas les poids du modèle IA ; ils sont téléchargés au premier lancement. Le fonctionnement dépend donc de la disponibilité du modèle et de la compatibilité de l'environnement.

## Structure

```text
ImageGuard/
├── app.py
├── plagiarism/
│   └── phash_detector.py
├── ai_detection/
│   └── classifier.py
├── database/
│   └── images/
├── requirements.txt
├── run_windows.bat
└── run_linux_mac.sh
```
