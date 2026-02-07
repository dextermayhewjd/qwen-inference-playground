import torch
from transformers import AutoModelForCausalLM, AutoTokenizer
from pathlib import Path

MODEL_DIR = Path("/home/fredkeira/Data/Qwen/Qwen2.5-0.5B-Instruct")


tok = AutoTokenizer.from_pretrained(MODEL_DIR, trust_remote_code=True)
model = AutoModelForCausalLM.from_pretrained(
    MODEL_DIR,
    dtype=torch.float16,
    device_map="cpu",
    trust_remote_code=True,
).eval()

text = "Hello"
inputs = tok(text, return_tensors="pt")
with torch.no_grad():
    out = model(**inputs, use_cache=False)
print("OK: loaded + forward. logits shape:", tuple(out.logits.shape))
