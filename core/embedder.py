from chromadb.utils.embedding_functions import ONNXMiniLM_L6_V2


class Embedder:
    """Creates embeddings using ChromaDB's lightweight ONNX MiniLM-L6-v2 model."""

    def __init__(self):
        self.model = ONNXMiniLM_L6_V2()

    def embed(self, text: str) -> list:
        return self.model([text])[0].tolist()

    def embed_batch(self, texts: list) -> list:
        if not texts:
            return []
        return [vec.tolist() for vec in self.model(texts)]