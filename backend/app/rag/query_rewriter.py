"""
Query rewriting for better retrieval
"""
import logging
import os
from typing import List
from groq import Groq
from ..config import Config

logger = logging.getLogger(__name__)

# Initialize Groq client
groq_client = Groq(api_key=os.environ.get("OPENAI_API_KEY"))

class QueryRewriter:
    """Rewrites queries for improved retrieval"""
    
    def __init__(self):
        self.client = groq_client
        self.model = Config.OPENAI_MODEL
    
    def rewrite(self, query: str, num_variations: int = 2) -> List[str]:
        """Generate multiple variations of a query for better retrieval"""
        prompt = f"""
        You are a query rewriter. Generate {num_variations} different ways to ask the same question for better document retrieval.
        Each variation should maintain the same meaning but use different wording, synonyms, and phrasing.
        
        Original query: {query}
        
        Provide only the rewritten queries, one per line.
        """
        
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are a helpful assistant that rewrites queries."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
                max_tokens=200
            )
            
            rewritten = response.choices[0].message.content.strip().split('\n')
            # Filter out empty lines and clean up
            rewritten = [q.strip() for q in rewritten if q.strip()]
            # Remove numbering if present
            rewritten = [q.lstrip('0123456789.-) ') for q in rewritten]
            
            # Include original query
            return [query] + rewritten[:num_variations]
            
        except Exception as e:
            logger.error(f"Query rewriting failed: {e}")
            return [query]  # Return original if rewriting fails