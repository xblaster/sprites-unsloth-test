from unsloth import FastLanguageModel
import torch
import numpy as np
from PIL import Image

def hex_to_rgba(hex_str):
    hex_str = hex_str.lstrip('#')
    return tuple(int(hex_str[i:i+2], 16) for i in (0, 2, 4, 6))

def dict_to_image(text, output_file="generated_planet.png"):
    """
    Décode la sortie LLM (Palette + Grille ASCII) en PNG réel.
    """
    try:
        palette_block = text.split("[IMAGE]")[0].replace("[PALETTE]", "").strip()
        image_block = text.split("[IMAGE]")[1].strip()
        
        palette = {}
        for line in palette_block.split("\n"):
            if ":" in line:
                char, hex_val = line.split(":", 1)
                palette[char.strip()] = hex_to_rgba(hex_val.strip())
                
        lines = image_block.split("\n")
            
        img_data = np.zeros((64, 64, 4), dtype=np.uint8)
        for row, line_chars in enumerate(lines):
            if row >= 64: break
            for col, char in enumerate(line_chars):
                if col >= 64: break
                if char in palette:
                    img_data[row, col] = palette[char]
                else:
                    img_data[row, col] = (0,0,0,0)
                    
        img = Image.fromarray(img_data, "RGBA")
        img.save(output_file, "PNG")
        print(f"✅ Génération réussie ! Fichier : {output_file}")
    except Exception as e:
        print(f"❌ Erreur lors de la reconstruction (problème hallucination ?) : {e}")
        print("Sortie texte LLM Brute :")
        print(text)

if __name__ == "__main__":
    # Charge le modèle Base + LORA entraîné
    max_seq_length = 4096
    
    print("Chargement du modèle (Base + LoRA) pour Inférence...")
    model, tokenizer = FastLanguageModel.from_pretrained(
        model_name = "lora_model_qwen_planets", # Le dossier sauvegardé à la fin du training
        max_seq_length = max_seq_length,
        dtype = None,
        load_in_4bit = True,
    )
    FastLanguageModel.for_inference(model) # Active le mode inference 2x plus rapide d'Unsloth

    # Demande de l'utilisateur
    demand = "Une immense planète rouge recouverte de cratères d'impact dorés."
    print(f"\nGénération de la prédiction visuelle pour : '{demand}'\nCela peut prendre plusieurs secondes...")
    
    messages = [
        {"role": "user", "content": f"Génère une image 64x64 de la planète : {demand}"}
    ]
    inputs = tokenizer.apply_chat_template(
        messages,
        tokenize = True,
        add_generation_prompt = True,
        return_tensors = "pt",
    ).to("cuda")

    # Génération textuelle
    # Note: On lui laisse assez de nouveau tokens de générer le long pavé 4096 char !
    outputs = model.generate(input_ids = inputs, max_new_tokens = 4500, use_cache = True)
    
    response = tokenizer.batch_decode(outputs)[0]
    
    # Séparation du blabla du ChatML pour ne garder que la réponse de l'assistant pure
    # L'assistant prompt dans chatml ressemble à <|im_start|>assistant\n
    if "<|im_start|>assistant\n" in response:
        assistant_response = response.split("<|im_start|>assistant\n")[-1].split("<|im_end|>")[0].strip()
    else:
        assistant_response = response
        
    print("\nTexte brut ASCII généré par Qwen. Décodage en image PNG...")
    
    dict_to_image(assistant_response, "c:\\dev\\agents\\sprites\\generated_planet.png")
