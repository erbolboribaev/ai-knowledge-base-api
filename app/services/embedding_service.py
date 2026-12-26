import numpy as np
from fastembed import TextEmbedding

from app.core.config import settings

# Loaded once per process (lazy singleton): loading the ONNX model is expensive.
_model: TextEmbedding | None = None


def get_embedding_model() -> TextEmbedding:
    """Lazily load the embedding model on first use."""
    global _model
    if _model is None:
        _model = TextEmbedding(model_name=settings.embedding_model)
    return _model


def _normalize(vectors: np.ndarray) -> np.ndarray:
    """L2-normalize each row so cosine similarity behaves as before."""
    norms = np.linalg.norm(vectors, axis=1, keepdims=True)
    return vectors / np.clip(norms, 1e-12, None)


def embed_text(text: str) -> list[float]:
    """Convert one text into a 384-dimensional vector."""
    return embed_texts([text])[0]


def embed_texts(texts: list[str]) -> list[list[float]]:
    """Convert several texts at once (batch); used when a document is split into chunks."""
    if not texts:
        return []
    model = get_embedding_model()
    vectors = np.array(list(model.embed(texts, batch_size=32)))
    return _normalize(vectors).tolist()
