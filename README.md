# Sprites & Unsloth Dataset Generator

Ce projet contient une série de scripts Python conçus pour l'extraction de `spritesheets` brutes et la création d'un jeu de données intelligent pour l'entraînement text-to-image avec `Unsloth` / `Llama-3` (ou n'importe quel LLM génératif pur).

## Installation des dépendances

Nous recommandons d'utiliser `uv` pour une installation rapide et fiable de l'environnement, configuré par défaut pour l'accélération matérielle Nvidia (CUDA 12.1).

```powershell
# 1. Créer et activer l'environnement virtuel
uv venv
.venv\Scripts\activate

# 2. Installer PyTorch avec le support CUDA en premier (obligatoire)
uv pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu121

# 3. Installer les autres dépendances d'IA et Unsloth
uv pip install -r requirements.txt
```

## Scripts disponibles

### 1. `slice_planets.py` & `fix_descriptions.py`
Découpe les planches de génération d'images contenant 32 planètes chacune en petits sprites individuels.
- Réalise un *Spill Suppression* chromatique : Remplacement intelligent du fond rose (magenta `#FF00FF`) pour créer une transparence anti-aliasée parfaite.
- Applique un redimensionnement `BOX` rigide pour forcer un aspect 64x64 Pixel Art natif (moyennage au lieu de flou).
- Associe chaque image découpée à une description textuelle générée/éditée.

### 2. `create_unsloth_dataset.py`
Ce script est le cœur de la conversion Image-vers-Texte pour LLM.
Parcourt le dossier `output_planets` et pour chaque fichier `.png` de 64x64 pixels :
- Isole les pixels visibles (ignore l'alpha < 1).
- Utilise **K-Means Clustering** pour trouver les 31 couleurs optimales composant l'image.
- Assigne une lettre ASCII unique (`B-Z, a-z, 0..`) à chaque couleur. La lettre `A` est toujours réservée pour représenter les pixels 100% transparents (`#00000000`).
- Convertit les pixels de la planète en une grille texte brute de `64 lignes de 64 caractères`.
- Pack le tout en format `ChatML` et annexe le texte depuis le fichier `.txt`.
- Sauvegarde la base de données finalisée localement sous **`dataset.jsonl`**, immédiatement prête à ingérer dans Unsloth (HuggingFace).

### 3. `reconstruct_image.py`
Ce script effectue le cheminement inverse : Text-vers-Image.
- Ouvre un dialogue contenant une `[PALETTE]` (dictionnaire JSON-like character->RGB) et une `[IMAGE]` (64 chaînes de caractères ASCII).
- Construit une matrice numpy aux dimensions 64x64x4.
- Recrée chaque pixel à la volée !
- Permet de valider instantanément que votre LLM a généré une planète compréhensible à partir d’une réponse texte générée à l'inférence.

## Architecture JSONL
Voici un aperçu d'une ligne dans `dataset.jsonl` :
```json
{"messages": [{"role": "user", "content": "Génère une image 64x64 de la planète : Gazeuse orange avec des bandes nuageuses."}, {"role": "assistant", "content": "[PALETTE]\nA:#00000000\nB:#EA8641FF\n...\n[IMAGE]\nAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA\n... AAAAAAACCCBBDBDDDDDDA... \n... (jusqu'à la 64ème ligne)"}]}
```
