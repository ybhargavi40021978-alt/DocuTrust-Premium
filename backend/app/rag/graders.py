"""
Graders for evaluating relevance, hallucinations, and quality
"""
import logging
import os
from typing import List, Dict, Any
from groq import Groq
from ..config import Config

logger = logging.getLogger(__name__)

# Initialize Groq client
groq_client = Groq(api_key=os.environ.get("OPENAI_API_KEY"))

class RelevanceGrader:
    """Grades the relevance of retrieved documents to a query"""
    
    def __init__(self):
        self.client = groq_client
        self.model = Config.OPENAI_MODEL
    
    def grade(self, query: str, document: str) -> float:
        """Grade relevance of a document to the query"""
        prompt = f"""
        You are a relevance grader. Rate how relevant the following document is to the query on a scale of 0-10.
        
        Query: {query}
        
        Document: {document[:1000]}
        
        Provide only the numeric score between 0 and 10.
        """
        
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are a helpful assistant that grades relevance."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.1,
                max_tokens=10
            )
            
            score = float(response.choices[0].message.content.strip())
            return score / 10.0
            
        except Exception as e:
            logger.error(f"Relevance grading failed: {e}")
            return 0.5

class HallucinationGrader:
    """Detects hallucinations in generated answers"""
    
    def __init__(self):
        self.client = groq_client
        self.model = Config.OPENAI_MODEL
    
    def grade(self, query: str, answer: str, contexts: List[Dict]) -> float:
        """Grade if the answer contains hallucinations"""
        if not contexts:
            return 0.1
            
        context_text = "\n\n".join([ctx['document'] for ctx in contexts[:3]])
        
        prompt = f"""
        You are a hallucination grader. Analyze if the answer contains information that is not supported by the provided context.
        
        Query: {query}
        
        Context:
        {context_text[:2000]}
        
        Answer:
        {answer}
        
        Rate the level of hallucination in the answer on a scale of 0-10 where:
        0 = Completely factual and supported by context
        10 = Completely hallucinated with no support from context
        
        Provide only the numeric score between 0 and 10.
        """
        
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are a helpful assistant that detects hallucinations."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.1,
                max_tokens=10
            )
            
            score = float(response.choices[0].message.content.strip())
            return score / 10.0
            
        except Exception as e:
            logger.error(f"Hallucination grading failed: {e}")
            return 0.3