import faiss
import numpy as np

def build_faiss_index(embeddings: np.ndarray) -> faiss.IndexFlatIP:
    """Build a cosine similarity FAISS index."""
    faiss.normalize_L2(embeddings)
    index = faiss.IndexFlatIP(embeddings.shape[1])
    index.add(embeddings)
    return index

def search_duplicates(index, embeddings: np.ndarray, k: int = 2):
    """Run nearest neighbor search."""
    return index.search(embeddings, k)

