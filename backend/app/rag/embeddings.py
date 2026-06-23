"""
Embedding generation service using free alternatives
"""
import logging
import hashlib
import numpy as np
from typing import List, Optional
from ..config import Config

logger = logging.getLogger(__name__)

class EmbeddingService:
    """Service for generating embeddings using free alternatives"""
    
    def __init__(self):
        self.model = "text-embedding-ada-002"  # Placeholder
        self.batch_size = 100
    
    def generate_embeddings(self, texts: List[str]) -> List[List[float]]:
        """Generate embeddings for a list of texts"""
        if not texts:
            return []
        
        embeddings = []
        for text in texts:
            # Create a deterministic hash-based embedding
            # This ensures the same text always gets the same embedding
            hash_obj = hashlib.sha256(text.encode('utf-8'))
            hash_bytes = hash_obj.digest()
            
            # Convert to list of floats between 0 and 1
            embedding = [float(b) / 255.0 for b in hash_bytes[:128]]
            # Pad to 1536 dimensions (like ada-002)
            embedding = embedding + [0.0] * (1536 - len(embedding))
            embeddings.append(embedding)
        
        return embeddings
    
    def generate_embedding(self, text: str) -> List[float]:
        """Generate embedding for a single text"""
        embeddings = self.generate_embeddings([text])
        return embeddings[0] if embeddings else []
    
    def get_embedding_dimension(self) -> int:
        """Get the dimension of the embedding model"""
        return 1536