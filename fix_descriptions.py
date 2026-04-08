import os
import sys

try:
    from PIL import Image
except ImportError:
    print("Pillow not installed. Attempting to install...")
    os.system(f"{sys.executable} -m pip install Pillow")
    from PIL import Image

output_dir = "c:\\dev\\agents\\sprites\\output_planets"
done_dir = "c:\\dev\\agents\\sprites\\input\\done"

# Nettoyage des anciens fichiers mal nommés (index 33 à 96)
def cleanup_old_files():
    for f in os.listdir(output_dir):
        if f[:2].isdigit():
            idx = int(f[:2])
            if idx >= 33:
                os.remove(os.path.join(output_dir, f))

cleanup_old_files()

descriptions_sheet2 = [
    # Row 1
    ("Terra_Cloudy", "Planète de type terrestre avec une météo très nuageuse."),
    ("Terra_Oceanic", "Merveilleuse planète bleue riche en océans et continents fertiles."),
    ("Terra_Verdant", "Monde luxuriant semblable à la Terre, dominé par des forêts denses."),
    ("Terra_Desertic", "Superbe planète habitable avec de vastes zones désertiques."),
    ("Grey_Storm", "Boule de gaz grise tourbillonnante et tempétueuse."),
    ("Rainbow_Gas_Giant", "Géante gazeuse aux splendides bandes nuageuses irisées."),
    ("Grey_Rings", "Grande planète grise striée entourée d'un système d'anneaux classique."),
    ("Lava_Cracks", "Astre magmatique parcouru de failles de lave rougeoyante."),
    # Row 2
    ("Dark_Neptune", "Planète océan ou gazeuse d'un bleu d'encre profond."),
    ("Green_Rings", "Planète grise ceinturée d'épaisses poussières interstellaires vertes."),
    ("Beige_Jovian", "Gigantesque monde gazeux aux rayures beige et marron."),
    ("Lava_World_2", "Surface rocheuse instable déchirée par d'intenses coulées de magma."),
    ("Blue_Crystals", "Astroïde hérissé de formations cristallines aigue-marine géantes."),
    ("Ice_Spikes", "Monde de glace parsemé d'immenses stalagmites gelées."),
    ("Ice_Cave", "Planète creuse dont la coquille de glace révèle un intérieur fascinant."),
    ("Purple_Geode", "Sphère rocailleuse incrustée de cristaux d'améthyste colossaux."),
    # Row 3
    ("Purple_Flora", "Biosphère dense végétale avec d'étranges fleurs géantes violettes."),
    ("Golden_Rings", "Merveille dorée entourée d'immenses anneaux lumineux."),
    ("Grey_Moon", "Astre mort et grisâtre constellé de cratères météoritiques."),
    ("Robot_Moon", "Petite lune claire semblant abriter une curieuse installation robotique."),
    ("Alien_Bioplasm", "Monde visqueux et organique, parcouru de veines de bioplasme."),
    ("Cyber_Green", "Planète artificielle parcourue de circuits électroniques lumineux verts."),
    ("Clockwork_Gold", "Structure sphérique en métal cuivré couverte de mystérieux engrenages."),
    ("Toxic_Swirl", "Atmosphère empoisonnée tourbillonnant de gaz verts et oranges."),
    # Row 4
    ("Fungal_Blue", "Écosystème fongique géant dominé par de grands champignons bleutés."),
    ("Fungal_Red", "Monde fongique tapissé de moisissures et surplombé par des champignons rouges."),
    ("Pearl_Orb", "Sphère mystique aux reflets nacrés rappelant une perle géante."),
    ("Ancient_Ruins", "Planète de sable abritant les ruines empilées d'une civilisation antique."),
    ("Deep_Ocean", "Océan global sombre où luisent d'étranges organismes abyssaux bioluminescents."),
    ("Clockwork_World", "Mécanisme planétaire doré composé d'engrenages et de cadrans géants."),
    ("Candy_Crystal", "Planète rose bonbon parsemée de cristaux colorés étincelants."),
    ("Barren_Desert", "Désert rocheux et craquelé sans aucune trace d'eau.")
]

descriptions_sheet3 = [
    # Row 1
    ("Ice_Caps", "Planète tellurique avec d'importantes calottes glaciaires."),
    ("Terra_Classic", "La classique planète bleue et verte hébergeant la vie."),
    ("Terra_Islands", "Monde insulaire couvert de vastes archipels verdoyants."),
    ("Terra_Continents", "Superbe biosphère avec de grands continents et des océans profonds."),
    ("Cracked_Ocean", "Croûte de glace d'un bleu éclatant fissurée de toutes parts."),
    ("Magma_Crust", "Boules de roches volcaniques traversées par le feu souterrain."),
    ("Purple_Rings", "Géante gazeuse aux tons violacés couronnée par un fin anneau."),
    ("Slime_World", "Astre toxique recouvert de marécages ou blob organiques verts."),
    # Row 2
    ("Toxic_Lime", "Atmosphère saturée de gaz nocifs vert pomme et oranges."),
    ("Neon_Stripes", "Planète gazeuse extrêmement lumineuse aux rayures fluos violettes et vertes."),
    ("Synthwave_Gas", "Bandes superposées de gaz néon cyan, rose et vert."),
    ("Abyssal_Gas", "Masse gazeuse d'un bleu marine très sombre."),
    ("Spike_Ice", "Monde gelé extrêmement hostile entouré de pics de glace acérés."),
    ("Dark_Lava", "Croûte de basalte noire abritant des rivières de lave incandescente."),
    ("Desert_Crystals", "Étendue sableuse marron parsemée d'éclats de minéraux bleus."),
    ("Tech_Vines", "Fusion entre machinerie cybernétique sombre et lianes organiques lumineuses."),
    # Row 3
    ("Terra_Lush", "Globe terrestre majestueux dominé par des conditions luxuriantes."),
    ("Grey_Rings_2", "Lourde planète rocheuse ou gazeuse, avec des anneaux gris et argentés."),
    ("Grand_Canyon", "Sertie de profonds canyons marrons et oranges s'étendant à perte de vue."),
    ("Desert_Temple", "Astre aride recelant un ancien temple millénaire érigé dans le sable."),
    ("Lava_Veins", "Réseau complexe de veines de feu serpentant sur la croûte planétaire."),
    ("Blood_Moon", "Astre stérile d'une teinte rougeâtre frappée par d'innombrables impacts."),
    ("Yellow_Crystals", "Désert de soufre jaune brillant parsemé d'excroissances cristalline cyans."),
    ("Purple_Forest", "Dense canopée d'arbres et de végétation d'un violet profond."),
    # Row 4
    ("Terra_Verde", "Belle proportion entre terres émergées et océans, riche en chlorophylle."),
    ("Violet_Thicket", "Broussaille épaisse violacée dominant l'intégralité du monde."),
    ("Green_Valleys", "Orographie fascinante faite de plateaux rocheux recouverts de mousse."),
    ("Ice_Diamond", "Structure cristalline blanche et acérée rappelant un diamant brut."),
    ("Matrix_Core", "Noyau de données cybernétiques brillant de motifs matriciels verts."),
    ("Coral_Reef", "Monde aquatique où affleurent de gigantesques récifs coralliens rouges."),
    ("Dark_Purple", "Ténèbres violacées brassées par de mystérieux courants telluriques."),
    ("Cosmic_Slime", "Boule organique et suintante évoluant dans le vide cosmique.")
]

tasks = [
    ("Gemini_Generated_Image_c8p8msc8p8msc8p8.png", descriptions_sheet2, 33),
    ("Gemini_Generated_Image_z4lizwz4lizwz4li.png", descriptions_sheet3, 65)
]

for file_name, descs, base_idx in tasks:
    input_path = os.path.join(done_dir, file_name)
    if not os.path.exists(input_path):
        print(f"Skipping {file_name}, not found.")
        continue
        
    print(f"Processing sheet {file_name} from idx {base_idx}...")
    
    img = Image.open(input_path).convert("RGBA")
    width, height = img.size
    cols, rows = 8, 4
    cell_w = width // cols
    cell_h = height // rows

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
            
            name, desc = descs[idx]
            current_id = base_idx + idx
            file_name_base = f"{current_id:02d}_{name}"
            
            sprite = sprite.resize((64, 64), Image.Resampling.BOX)
            
            image_path = os.path.join(output_dir, f"{file_name_base}.png")
            sprite.save(image_path, "PNG")
            
            txt_path = os.path.join(output_dir, f"{file_name_base}.txt")
            with open(txt_path, "w", encoding="utf-8") as ft:
                ft.write(desc)
                
            idx += 1

print("Descriptions and sprites perfectly aligned and generated!")
