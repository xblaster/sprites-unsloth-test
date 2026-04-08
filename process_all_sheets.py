import os
import sys
import random
import shutil

try:
    from PIL import Image
except ImportError:
    print("Pillow not installed. Attempting to install...")
    os.system(f"{sys.executable} -m pip install Pillow")
    from PIL import Image

input_dir = "c:\\dev\\agents\\sprites\\input"
done_dir = os.path.join(input_dir, "done")
output_dir = "c:\\dev\\agents\\sprites\\output_planets"
os.makedirs(done_dir, exist_ok=True)
os.makedirs(output_dir, exist_ok=True)

biome_types = [
    "tellurique", "gazeuse", "oceanique", "desertique", "de_glace", "volcanique", 
    "toxique", "sterile", "cristalline", "marecageuse", "radioactive", "luxuriante"
]
colors = [
    "rouge", "bleue", "verte", "jaune", "orange", "violette", "cyan", "brune", 
    "doree", "grise", "noire", "blanche", "emeraude", "magenta", "cendre"
]
features = [
    "entouree de fins anneaux",
    "parcourue de gigantesques canyons",
    "recouverte de crateres d'impact",
    "balayee par des tempetes incessantes",
    "abritant une biosphere mysterieuse",
    "marquee par une activite sismique extreme",
    "illuminee par des aurores boreales permanentes",
    "possedant une atmosphere extremement dense",
    "dont la croute abrite un ocean souterrain",
    "constituee de mineraux inconnus",
    "ou flottent des continents entiers"
]

def generate_random_planet_desc():
    b = random.choice(biome_types)
    c = random.choice(colors)
    f = random.choice(features)
    name = f"Planet_{b.capitalize()}_{c.capitalize()}"
    desc = f"Une planète {b.replace('_', ' ')} aux tons de nature {c}, {f}."
    return name, desc

# Find continuous index starting point based on output directory content
max_idx = 0
for f in os.listdir(output_dir):
    if f.endswith(".png") and f[:2].isdigit():
        idx_str = f.split("_")[0]
        if idx_str.isdigit():
            max_idx = max(max_idx, int(idx_str))
start_idx = max_idx + 1

for file_name in os.listdir(input_dir):
    if not file_name.endswith(".png"):
        continue
    
    input_path = os.path.join(input_dir, file_name)
    print(f"Processing sheet {file_name}...")
    
    img = Image.open(input_path).convert("RGBA")
    width, height = img.size
    cols, rows = 8, 4
    cell_w = width // cols
    cell_h = height // rows

    for row in range(rows):
        for col in range(cols):
            left = col * cell_w
            upper = row * cell_h
            right = left + cell_w
            lower = upper + cell_h
            
            box = (left, upper, right, lower)
            sprite = img.crop(box)
            pixels = sprite.load()
            w, h = sprite.size
            
            for y in range(h):
                for x in range(w):
                    r, g, b, a = pixels[x, y]
                    if r > 240 and g < 15 and b > 240:
                        pixels[x, y] = (0, 0, 0, 0)
                    else:
                        rn, gn, bn = r / 255.0, g / 255.0, b / 255.0
                        m = max(0.0, min(rn, bn) - gn)
                        
                        if m > 0.01:
                            alpha = max(0.0, min(1.0, 1.0 - m))
                            if alpha < 0.01:
                                pixels[x, y] = (0, 0, 0, 0)
                            else:
                                r0 = (rn - (1.0 - alpha)) / alpha
                                g0 = gn / alpha
                                b0 = (bn - (1.0 - alpha)) / alpha
                                
                                r0 = max(0.0, min(1.0, r0))
                                g0 = max(0.0, min(1.0, g0))
                                b0 = max(0.0, min(1.0, b0))
                                
                                pixels[x, y] = (int(r0 * 255), int(g0 * 255), int(b0 * 255), int(alpha * 255))
            
            name, desc = generate_random_planet_desc()
            file_name_base = f"{start_idx:02d}_{name}"
            
            # Apply 64x64 crisp box downsampling
            sprite = sprite.resize((64, 64), Image.Resampling.BOX)
            
            image_path = os.path.join(output_dir, f"{file_name_base}.png")
            sprite.save(image_path, "PNG")
            
            txt_path = os.path.join(output_dir, f"{file_name_base}.txt")
            with open(txt_path, "w", encoding="utf-8") as ft:
                ft.write(desc)
                
            start_idx += 1
            
    # Move processed sheet to done
    shutil.move(input_path, os.path.join(done_dir, file_name))
    print(f"Moved {file_name} to {done_dir}")

print("All sheets processed!")
