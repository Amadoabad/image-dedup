from typing import List, Set
import numpy as np

from utils.images import get_resolution
from utils.faiss_utils import build_faiss_index, search_duplicates

def find_duplicates(
        image_paths: List[str], embeddings: np.ndarray, threshold: float
        ) -> Set[str]:
    """Find duplicates using FAISS and return set of files to delete."""
    index = build_faiss_index(embeddings)
    D, I = search_duplicates(index, embeddings, k=2)

    to_delete = list()
    og = list()

    for idx, (sim, neighbor_idx) in enumerate(zip(D[:, 1], I[:, 1])):
        if sim >= threshold:
            img1, img2 = image_paths[idx], image_paths[neighbor_idx]
            if img1 == img2:
               continue
            
            if get_resolution(img1) >= get_resolution(img2):
                to_delete.append(img2)
                og.append(img1)
            else:
                to_delete.append(img1)
                og.append(img2)
    return to_delete, og

