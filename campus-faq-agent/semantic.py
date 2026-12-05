"""Local sentence embeddings (all-MiniLM-L6-v2 via fastembed). No API key; text stays on the server."""
import os
from functools import lru_cache

MODEL = "sentence-transformers/all-MiniLM-L6-v2"


@lru_cache(maxsize=1)
def load_embedder():
    """Returns a function text -> unit vector, or None (keyword-only mode) if unavailable."""
    if os.getenv("FAQ_SEMANTIC", "1") == "0":
        return None
    try:
        import numpy as np
        from fastembed import TextEmbedding
        local = os.getenv("EMBED_MODEL_DIR")
        model = TextEmbedding(MODEL, **({"specific_model_path": local} if local else {}))

        @lru_cache(maxsize=10000)
        def embed(text):
            v = np.asarray(next(iter(model.embed([text]))), dtype="float32")
            return v / np.linalg.norm(v)
        embed("warm up")
        return embed
    except Exception as e:
        print(f"Semantic search unavailable, using keywords only: {e}")
        return None
