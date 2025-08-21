import os
import numpy as np

from config.settings import settings
from models.embedder import Embedder
from utils.images import load_images
from pipeline.deduplicator import find_duplicates
from tqdm import tqdm


def main():
    print("[INFO] Loading model...")
    embedder = Embedder(settings.MODEL_NAME)

    print("[INFO] Loading images...")
    image_paths = load_images(settings.IMAGE_DIR)
    if not image_paths:
        print("[ERROR] No images found.")
        return

    print(f"[INFO] Extracting embeddings for {len(image_paths)} images...")
    embeddings, valid_paths = [], []
    for path in tqdm(image_paths, desc="Embedding images"):
        emb = embedder.get_embedding(path)
        if emb is not None:
            embeddings.append(emb)
            valid_paths.append(path)

    embeddings = np.vstack(embeddings)

    print("[INFO] Finding duplicates...")
    to_delete, og = find_duplicates(valid_paths, embeddings, settings.SIMILARITY_THRESHOLD)

    if not to_delete or not og:
        print("[INFO] No duplicates found.")
        return

    print(f"[INFO] Found {len(to_delete)} duplicates, and {len(og)}.")
    
    with open('dups', "w") as dups_file:
        for dup, org in zip(to_delete, og):
            dups_file.write(f"{dup}\t\t\t{org}\n")
            
    for path in to_delete:

        if not settings.DRY_RUN:
            try:
                os.remove(path)
                print(f"[DELETED] {path}")
            except FileNotFoundError:
                print(f"[ERROR] File not found: {path}")
                continue

        else:
            print(f"[DUPLICATE] {path}")


if __name__ == "__main__":
    main()

