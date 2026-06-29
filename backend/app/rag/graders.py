"""
Graders for evaluating relevance, hallucinations, and quality
"""
import logging
from typing import List, Dict, Any
from ..config import Config

logger = logging.getLogger(__name__)

class RelevanceGrader:
    """Grades the relevance of retrieved documents to a query"""
    
    def __init__(self):
        self.model = Config.OPENAI_MODEL
    
    def grade(self, query: str, document: str) -> float:
        """Grade relevance of a document to the query using simple text matching"""
        if not query or not document:
            return 0.5
        
        # Convert to lowercase for case-insensitive matching
        query_words = set(query.lower().split())
        doc_words = set(document.lower().split())
        
        if not query_words or not doc_words:
            return 0.5
        
        # Calculate Jaccard similarity (intersection over union)
        intersection = query_words.intersection(doc_words)
        union = query_words.union(doc_words)
        
        if not union:
            return 0.5
        
        score = len(intersection) / len(union)
        
        # Boost score if exact phrases match
        query_phrases = [q for q in query.lower().split('.') if len(q.split()) > 2]
        for phrase in query_phrases:
            if phrase.strip() in document.lower():
                score = min(score + 0.1, 1.0)
        
        return min(score, 1.0)

class HallucinationGrader:
    """Detects hallucinations in generated answers"""
    
    def __init__(self):
        self.model = Config.OPENAI_MODEL
    
    def grade(self, query: str, answer: str, contexts: List[Dict]) -> float:
        """Grade if the answer contains hallucinations using context overlap"""
        if not contexts or not answer:
            return 0.5
        
        # Combine context text
        context_text = " ".join([ctx.get('document', '') for ctx in contexts[:3]])
        
        if not context_text:
            return 0.5
        
        # Check how much of the answer appears in the context
        answer_words = set(answer.lower().split())
        context_words = set(context_text.lower().split())
        
        if not answer_words:
            return 0.5
        
        # Calculate overlap ratio
        overlap = len(answer_words.intersection(context_words))
        total = len(answer_words)
        
        if total == 0:
            return 0.5
        
        # Higher overlap = less hallucination
        hallucination_score = 1 - (overlap / total)
        
        # Penalize if answer is very short
        if len(answer_words) < 5:
            hallucination_score = min(hallucination_score + 0.2, 1.0)
        
        return min(hallucination_score, 1.0)