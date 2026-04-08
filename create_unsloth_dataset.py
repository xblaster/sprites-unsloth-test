import os
import sys
import json
import string
import warnings

try:
    import numpy as np
    from sklearn.cluster import KMeans
    from PIL import Image
except ImportError:
    print("Installing requirements...")
    os.system(f"{sys.executable} -m pip install Pillow numpy scikit-learn")
    import numpy as np
    from sklearn.cluster import KMeans
    from PIL import Image

warnings.filterwarnings("ignore")

output_dir = "c:\\dev\\agents\\sprites\\output_planets"
dataset_path = "c:\\dev\\agents\\sprites\\dataset.jsonl"

def rgba_to_hex(r, g, b, a):
    return f"#{int(r):02X}{int(g):02X}{int(b):02X}{int(a):02X}"

palette_chars = string.ascii_uppercase + string.ascii_lowercase + string.digits

dataset = []

# Filter PNGs
files = [f for f in sorted(os.listdir(output_dir)) if f.endswith(".png")]

for idx, file_name in enumerate(files):
    base_name = file_name[:-4]
    img_path = os.path.join(output_dir, file_name)
    txt_path = os.path.join(output_dir, base_name + ".txt")
    
    if not os.path.exists(txt_path):
        continue
        
    with open(txt_path, "r", encoding="utf-8") as f:
        description = f.read().strip()
        
    img = Image.open(img_path).convert("RGBA")
    data = np.array(img).reshape(-1, 4)
    
    # Isoler les pixels 100% transparents pour qu'ils aient la lettre 'A'
    transparent_mask = data[:, 3] == 0
    visible_pixels = data[~transparent_mask]
    
    char_map = "A" # A will always be pure transparent #00000000
    palette_dict = {"A": "#00000000"}
    
    final_chars = np.full(4096, "A", dtype=object)
    
    if len(visible_pixels) > 0:
        # Quantisation K-Means en 31 couleurs visibles max.
        n_colors = min(31, len(np.unique(visible_pixels, axis=0)))
        kmeans = KMeans(n_clusters=n_colors, random_state=42, n_init="auto").fit(visible_pixels)
        
        # Construction de la palette
        for i, center in enumerate(kmeans.cluster_centers_):
            c_char = palette_chars[i + 1] # Skip 'A'
            palette_dict[c_char] = rgba_to_hex(*center)
            
        # Assigner la bonne lettre à chaque pixel visible
        visible_chars = np.array([palette_chars[label + 1] for label in kmeans.labels_])
        final_chars[~transparent_mask] = visible_chars
        
    # Reconstruire la matrice 64x64
    grid = final_chars.reshape(64, 64)
    image_str = "\n".join("".join(row) for row in grid)
    
    # Texte complet pour l'assistant
    palette_str = "[PALETTE]\n" + "\n".join(f"{k}:{v}" for k, v in palette_dict.items())
    content_assistant = f"{palette_str}\n[IMAGE]\n{image_str}"
    
    # Texte du user
    content_user = f"Génère une image 64x64 de la planète : {description}"
    
    conversation = {
        "messages": [
            {"role": "user", "content": content_user},
            {"role": "assistant", "content": content_assistant}
        ]
    }
    dataset.append(conversation)
    print(f"Processed {idx+1}/{len(files)}: {base_name}")

with open(dataset_path, "w", encoding="utf-8") as f:
    for item in dataset:
        f.write(json.dumps(item, ensure_ascii=False) + "\n")

print(f"\nDataset successfully created at {dataset_path} with {len(dataset)} examples.")
