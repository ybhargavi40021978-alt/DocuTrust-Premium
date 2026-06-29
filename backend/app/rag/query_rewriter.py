"""
Query rewriting for better retrieval
"""
import logging
from typing import List
from ..config import Config

logger = logging.getLogger(__name__)

class QueryRewriter:
    """Rewrites queries for improved retrieval"""
    
    def __init__(self):
        self.model = Config.OPENAI_MODEL
    
    def rewrite(self, query: str, num_variations: int = 2) -> List[str]:
        """Generate multiple variations of a query for better retrieval"""
        variations = [query]
        
        # Basic variations based on question type
        query_lower = query.lower()
        
        # What/Which questions
        if "what" in query_lower or "which" in query_lower:
            variations.append(query.replace("What", "Tell me about"))
            variations.append(query.replace("What", "Explain"))
            variations.append(query.replace("Which", "Tell me about"))
        
        # How questions
        elif "how" in query_lower:
            variations.append(query.replace("How", "In what way"))
            variations.append(query.replace("How", "What is the process for"))
            variations.append(query.replace("How", "Explain how"))
        
        # Why questions
        elif "why" in query_lower:
            variations.append(query.replace("Why", "What is the reason for"))
            variations.append(query.replace("Why", "Explain why"))
            variations.append(query.replace("Why", "What causes"))
        
        # Compare questions
        elif "compare" in query_lower or "difference" in query_lower:
            variations.append(query.replace("Compare", "What are the differences between"))
            variations.append(query.replace("Compare", "How do"))
            variations.append(query.replace("difference", "differences"))
        
        # General variations
        else:
            variations.append(f"Tell me about {query}")
            variations.append(f"Explain {query}")
            variations.append(f"Information about {query}")
        
        # Remove duplicates and limit
        seen = set()
        unique_variations = []
        for v in variations:
            if v not in seen:
                seen.add(v)
                unique_variations.append(v)
        
        return unique_variations[:num_variations + 1]