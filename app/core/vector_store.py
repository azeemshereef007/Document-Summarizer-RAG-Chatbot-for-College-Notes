import chromadb
from chromadb.utils import embedding_functions
from sentence_transformers import SentenceTransformer
import uuid
from typing import List, Dict

class VectorStore:
    def __init__(self, collection_name: str = "document_chunks"):
        self.client = chromadb.PersistentClient(path="./data/chromadb")
        
        # Use Sentence Transformer for embeddings
        # Note: ChromaDB has built-in support, but we can also manage it explicitly if needed.
        # Here we use the default embedding function or a specific one.
        # For 'all-mpnet-base-v2', we can use the sentence_transformers library directly 
        # or let Chroma handle it if we pass the model name.
        
        # Explicitly using SentenceTransformer for control
        self.model = SentenceTransformer('all-mpnet-base-v2')
        
        self.collection = self.client.get_or_create_collection(
            name=collection_name,
            metadata={"hnsw:space": "cosine"}
        )

    def add_chunks(self, chunks: List[str], metadata: List[Dict]):
        """Generates embeddings and adds chunks to the vector store."""
        if not chunks:
            return

        embeddings = self.model.encode(chunks).tolist()
        ids = [str(uuid.uuid4()) for _ in chunks]
        
        self.collection.add(
            documents=chunks,
            embeddings=embeddings,
            metadatas=metadata,
            ids=ids
        )

    def query(self, query_text: str, n_results: int = 5):
        """Queries the vector store for relevant chunks."""
        query_embedding = self.model.encode([query_text]).tolist()
        
        results = self.collection.query(
            query_embeddings=query_embedding,
            n_results=n_results
        )
        return results

# Singleton instance
vector_store = VectorStore()
