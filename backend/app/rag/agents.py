"""
RAG agents for research, answer generation, and verification
"""
import logging
from typing import List, Dict, Any
from ..config import Config

logger = logging.getLogger(__name__)

class BaseAgent:
    """Base agent class"""
    
    def __init__(self):
        self.model = Config.OPENAI_MODEL

class ResearchAgent(BaseAgent):
    """Agent responsible for researching and synthesizing information"""
    
    def research(self, query: str, contexts: List[Dict]) -> Dict:
        """Research and synthesize information from contexts"""
        if not contexts:
            return {
                'synthesis': 'No context available.',
                'key_points': ['No information found.'],
                'relevant_count': 0
            }
        
        # Extract key points from contexts
        key_points = []
        full_synthesis = []
        
        for i, ctx in enumerate(contexts[:5]):
            doc = ctx.get('document', '')
            if doc:
                # Take first 300 characters as a summary
                summary = doc[:300] + '...' if len(doc) > 300 else doc
                key_points.append(f"Source {i+1}: {summary}")
                full_synthesis.append(doc)
        
        # Combine all text for synthesis
        synthesis = "\n\n".join(full_synthesis) if full_synthesis else 'No information found.'
        
        return {
            'synthesis': synthesis[:1000] + '...' if len(synthesis) > 1000 else synthesis,
            'key_points': key_points,
            'relevant_count': len(contexts)
        }

class AnswerAgent(BaseAgent):
    """Agent responsible for generating answers"""
    
    def generate(self, query: str, contexts: List[Dict]) -> str:
        """Generate an answer based on contexts"""
        if not contexts:
            return "I don't have enough information to answer this question. Please upload relevant documents."
        
        # Combine context information
        context_texts = []
        for i, ctx in enumerate(contexts[:5]):
            doc = ctx.get('document', '')
            if doc:
                # Clean and truncate context
                clean_doc = doc.replace('\n', ' ').strip()
                if len(clean_doc) > 500:
                    clean_doc = clean_doc[:500] + '...'
                context_texts.append(f"Source {i+1}: {clean_doc}")
        
        if not context_texts:
            return "No relevant information found in the documents."
        
        # Create a structured answer
        answer_parts = []
        answer_parts.append(f"Based on the available information regarding '{query}':\n")
        
        for text in context_texts:
            answer_parts.append(f"• {text}")
        
        # Add a summary
        if contexts:
            all_text = " ".join([ctx.get('document', '') for ctx in contexts[:3]])
            words = all_text.split()
            if words:
                summary = " ".join(words[:50])
                answer_parts.append(f"\nSummary: {summary}...")
        
        return "\n".join(answer_parts)

class VerificationAgent(BaseAgent):
    """Agent responsible for verifying answers"""
    
    def verify(self, answer: str, contexts: List[Dict]) -> Dict:
        """Verify the accuracy of an answer"""
        if not contexts:
            return {
                'verified': False,
                'confidence': 0,
                'feedback': 'No context available for verification'
            }
        
        # Combine context text
        context_text = " ".join([ctx.get('document', '') for ctx in contexts[:3]])
        
        if not context_text or not answer:
            return {
                'verified': False,
                'confidence': 20,
                'feedback': 'Unable to verify answer due to missing data'
            }
        
        # Check if answer content appears in context
        answer_words = set(answer.lower().split())
        context_words = set(context_text.lower().split())
        
        if not answer_words:
            return {
                'verified': False,
                'confidence': 0,
                'feedback': 'Answer is empty'
            }
        
        # Calculate overlap percentage
        overlap = len(answer_words.intersection(context_words))
        confidence = min(int((overlap / len(answer_words)) * 100), 100)
        
        # Determine verification status
        if confidence >= 70:
            status = 'supported'
            feedback = 'Answer is well supported by the context'
        elif confidence >= 40:
            status = 'partially_supported'
            feedback = 'Answer is partially supported by the context'
        elif confidence >= 20:
            status = 'partially_supported'
            feedback = 'Answer has limited support from the context'
        else:
            status = 'unsupported'
            feedback = 'Answer is not supported by the context'
        
        return {
            'verified': confidence >= 50,
            'status': status,
            'confidence': confidence,
            'feedback': feedback
        }