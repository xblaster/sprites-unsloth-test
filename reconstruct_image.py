import sys
import numpy as np
from PIL import Image
import json

def hex_to_rgba(hex_str):
    hex_str = hex_str.lstrip('#')
    return tuple(int(hex_str[i:i+2], 16) for i in (0, 2, 4, 6))

def reconstruct(text, output_file="reconstructed.png"):
    palette_block = text.split("[IMAGE]")[0].replace("[PALETTE]", "").strip()
    image_block = text.split("[IMAGE]")[1].strip()
    
    # Parser la palette
    palette = {}
    for line in palette_block.split("\n"):
        if ":" in line:
            char, hex_val = line.split(":", 1)
            palette[char.strip()] = hex_to_rgba(hex_val.strip())
            
    # Lire et construire l'image
    lines = image_block.split("\n")
        
    img_data = np.zeros((64, 64, 4), dtype=np.uint8)
    for row, line_chars in enumerate(lines):
        if row >= 64: break
        for col, char in enumerate(line_chars):
            if col >= 64: break
            if char in palette:
                img_data[row, col] = palette[char]
            else:
                img_data[row, col] = (0,0,0,0) # pixel vide au cas ou
                
    img = Image.fromarray(img_data, "RGBA")
    img.save(output_file, "PNG")
    print(f"L'image a été reconstruite à partir du texte avec succès : {output_file}")


if __name__ == "__main__":
    dataset_path = "c:\\dev\\agents\\sprites\\dataset.jsonl"
    print("Vérification de la reconstruction depuis la première ligne du dataset...")
    with open(dataset_path, "r", encoding="utf-8") as f:
        first_line = json.loads(f.readline())
        
    assistant_text = first_line["messages"][1]["content"]
    reconstruct(assistant_text, "c:\\dev\\agents\\sprites\\test_reconstruct.png")
