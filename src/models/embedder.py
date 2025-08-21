import torch
import numpy as np
from transformers import AutoImageProcessor, AutoModel
from PIL import Image

class Embedder:
    def __init__(self, model_name: str):
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        self.processor = AutoImageProcessor.from_pretrained(model_name, use_fast=True)
        self.model = AutoModel.from_pretrained(model_name).to(self.device)

    def get_embedding(self, img_path: str) -> np.ndarray | None:
        """Return normalized embedding for an image, or None if it fails."""
        try:
            image = Image.open(img_path).convert("RGB")
            inputs = self.processor(images=image, return_tensors="pt").to(self.device)
            with torch.no_grad():
                emb = self.model(**inputs).last_hidden_state.mean(dim=1)
            emb = torch.nn.functional.normalize(emb, dim=-1)
            return emb.cpu().numpy().astype("float32")
        except Exception as e:
            print(f"[WARN] Skipping {img_path}: {e}")
            return None

