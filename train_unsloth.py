from unsloth import FastLanguageModel
import torch
from datasets import load_dataset
from unsloth.chat_templates import get_chat_template
from transformers import TrainingArguments
from trl import SFTTrainer

# 1. Paramètres généraux de configuration
max_seq_length = 4096 # Important d'avoir une bonne longueur car les images 64x64 prennent environ ~4300 caractères (tokens).
dtype = None
load_in_4bit = True

# Utilisation de Qwen 8B Instruct (Compatible ChatML/Texte-to-Texte) via Unsloth.
# À ajuster avec le suffixe correct de huggingface si nécessaire (ex: unsloth/Qwen2.5-7B-Instruct-bnb-4bit)
model_name = "unsloth/Qwen3.5-8B-Instruct-bnb-4bit"

print("Chargement du modèle et du tokenizer...")
try:
    model, tokenizer = FastLanguageModel.from_pretrained(
        model_name = model_name,
        max_seq_length = max_seq_length,
        dtype = dtype,
        load_in_4bit = load_in_4bit,
    )
except Exception as e:
    print(f"Modèle Introuvable. Fallback sur Qwen2.5-7B... ({e})")
    model, tokenizer = FastLanguageModel.from_pretrained(
        model_name = "unsloth/Qwen2.5-7B-Instruct-bnb-4bit",
        max_seq_length = max_seq_length,
        dtype = dtype,
        load_in_4bit = load_in_4bit,
    )

# 2. Configuration Peft (LoRA) pour le fine-tuning
model = FastLanguageModel.get_peft_model(
    model,
    r = 16, # Rang du LoRA (16 ou 32 est idéal pour apprendre la logique spatiale)
    target_modules = ["q_proj", "k_proj", "v_proj", "o_proj",
                      "gate_proj", "up_proj", "down_proj"],
    lora_alpha = 16,
    lora_dropout = 0,
    bias = "none",
    use_gradient_checkpointing = "unsloth",
    random_state = 3407,
)

# 3. Formatage ChatML de nos données textuelles
tokenizer = get_chat_template(
    tokenizer,
    chat_template = "chatml",
    mapping = {"role" : "role", "content" : "content", "user" : "user", "assistant" : "assistant"}
)

def formatting_prompts_func(examples):
    convos = examples["messages"]
    texts = [tokenizer.apply_chat_template(convo, tokenize=False, add_generation_prompt=False) for convo in convos]
    return { "text" : texts }

print("Chargement et préparation du dataset JSONL...")
dataset = load_dataset("json", data_files="dataset.jsonl", split="train")
dataset = dataset.map(formatting_prompts_func, batched = True)

# 4. Entraînement
trainer = SFTTrainer(
    model = model,
    tokenizer = tokenizer,
    train_dataset = dataset,
    dataset_text_field = "text",
    max_seq_length = max_seq_length,
    dataset_num_proc = 2,
    packing = False,
    args = TrainingArguments(
        per_device_train_batch_size = 2, # Petite taille de batch car le contexte est long
        gradient_accumulation_steps = 4,
        warmup_steps = 5,
        max_steps = 60, # Suffisant pour voir les premiers acquis si dataset petit, à monter a ~200+
        learning_rate = 2e-4,
        fp16 = not torch.cuda.is_bf16_supported(),
        bf16 = torch.cuda.is_bf16_supported(),
        logging_steps = 1,
        optim = "adamw_8bit",
        weight_decay = 0.01,
        lr_scheduler_type = "linear",
        seed = 3407,
        output_dir = "outputs",
    ),
)

print("⚡ Début de l'entraînement Unsloth...")
trainer_stats = trainer.train()

# 5. Sauvegarde des poids LoRA générés
output_lora = "lora_model_qwen_planets"
print(f"Sauvegarde de l'adaptateur LoRA dans le dossier '{output_lora}'...")
model.save_pretrained(output_lora)
tokenizer.save_pretrained(output_lora)
print("Entraînement terminé !")
