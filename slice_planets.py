import os
import sys

try:
    from PIL import Image
except ImportError:
    print("Pillow not installed. Attempting to install...")
    os.system(f"{sys.executable} -m pip install Pillow")
    from PIL import Image

input_path = "c:\\dev\\agents\\sprites\\input\\Gemini_Generated_Image_crcsnecrcsnecrcs.png"
output_dir = "c:\\dev\\agents\\sprites\\output_planets"
os.makedirs(output_dir, exist_ok=True)

img = Image.open(input_path).convert("RGBA")
width, height = img.size
cols, rows = 8, 4
cell_w = width // cols
cell_h = height // rows

descriptions = [
    ("Jupiter_Like", "Gazeuse orange avec des bandes nuageuses."),
    ("Cyan_Rings", "Une planète cyan entourée d'un magnifique anneau planétaire."),
    ("Brown_Barren", "Planète stérile et rocheuse de couleur brune."),
    ("Mars_Like", "Planète rouge désertique recouverte de cratères."),
    ("Ice_World", "Monde de glace fracturé par d'intenses canyons profonds."),
    ("Lava_World", "Planète volcanique où la lave bouillonne à la surface."),
    ("Jungle_World", "Planète tellurique recouverte de forêts denses et vertes."),
    ("Toxic_Purple", "Planète toxique avec une atmosphère violette épaisse."),
    ("Orange_Gas_Giant", "Gazeuse géante aux tons orangés."),
    ("Cyan_Rings_2", "Planète aux anneaux cyan brillants dans l'espace."),
    ("Rocky_Brown", "Astre rocailleux sans atmosphère apparente."),
    ("Earth_Like", "Planète habitable bleue et verte, semblant abriter la vie."),
    ("Cracked_Ice", "Planète gelée dont la croûte est fracturée."),
    ("Volcanic_Dark", "Monde infernal recouvert de magma en éruption."),
    ("Desert_Yellow", "Planète désertique balayée par des vents de sable dorés."),
    ("Alien_Purple", "Monde aux motifs étranges et violets, potentiellement alien."),
    ("Blue_Gas_Giant", "Géante gazeuse aux teintes de bleu profond."),
    ("Craters_Brown", "Planète morte couverte de cratères d'impact."),
    ("Archipelago_World", "Planète océanique parsemée d'îles et de continents verdoyants."),
    ("Red_Desert", "Monde aride dominé par des sables rouges riches en fer."),
    ("Frozen_Ocean", "Planète entièrement recouverte d'un océan gelé."),
    ("Magma_Planet", "Croûte sombre déchirée par des rivières de lave incandescente."),
    ("Golden_Desert", "Planète recouverte de dunes de sable jaune or."),
    ("Swamp_World", "Monde marécageux à l'atmosphère lourde et verdâtre."),
    ("Striped_Orange", "Planète striée de nuages orangés très denses."),
    ("Smooth_Green", "Planète à la surface lisse et à l'atmosphère émeraude."),
    ("Crimson_World", "Planète cramoisie évoquant un monde mystérieux."),
    ("Terra_Nova", "Monde luxuriant avec de vastes océans bleus et des continents verts."),
    ("Ice_Cracks", "Planète de glace bleue parcourue de profondes crevasses."),
    ("Yellow_Barren", "Astre stérile composé de minéraux jaunes brillants."),
    ("Purple_Swirls", "Planète mystérieuse avec de grands tourbillons violets."),
    ("Green_Bio", "Planète foisonnante d'une biosphère verdoyante étrange.")
]

idx = 0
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
                # If exact magenta (or close enough) background
                if r > 240 and g < 15 and b > 240:
                    pixels[x, y] = (0, 0, 0, 0)
                else:
                    # Chroma keying logic to remove magenta spill and recover alpha
                    rn, gn, bn = r / 255.0, g / 255.0, b / 255.0
                    m = max(0.0, min(rn, bn) - gn)
                    
                    if m > 0.01: # Has some magenta tint
                        alpha = max(0.0, min(1.0, 1.0 - m))
                        if alpha < 0.01:
                            pixels[x, y] = (0, 0, 0, 0)
                        else:
                            # Recover natural colors
                            r0 = (rn - (1.0 - alpha)) / alpha
                            g0 = gn / alpha
                            b0 = (bn - (1.0 - alpha)) / alpha
                            
                            r0 = max(0.0, min(1.0, r0))
                            g0 = max(0.0, min(1.0, g0))
                            b0 = max(0.0, min(1.0, b0))
                            
                            pixels[x, y] = (int(r0 * 255), int(g0 * 255), int(b0 * 255), int(alpha * 255))
        
        name, desc = descriptions[idx]
        file_name = f"{idx+1:02d}_{name}"
        
        # Redimensionnement en 64x64 avec l'option BOX (idéal pour downscaler du pixel art upscalé)
        sprite = sprite.resize((64, 64), Image.Resampling.BOX)
        
        image_path = os.path.join(output_dir, f"{file_name}.png")
        sprite.save(image_path, "PNG")
        
        idx += 1
        print(f"Processed {idx}/32...")

print(f"Successfully generated {idx} planets with perfect semi-transparent edges in {output_dir}")
