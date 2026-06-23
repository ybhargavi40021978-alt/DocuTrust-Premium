"""
RAG agents for research, answer generation, and verification
"""
import logging
import os
from typing import List, Dict, Any
from groq import Groq
from ..config import Config

logger = logging.getLogger(__name__)

# Initialize Groq client
groq_client = Groq(api_key=os.environ.get("OPENAI_API_KEY"))

class BaseAgent:
    """Base agent class"""
    
    def __init__(self):
        self.client = groq_client
        self.model = Config.OPENAI_MODEL
    
    def _call_api(self, messages: List[Dict], temperature: float = 0.3) -> str:
        """Call Groq API"""
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=temperature,
                max_tokens=500
            )
            return response.choices[0].message.content
        except Exception as e:
            logger.error(f"API call failed: {e}")
            return ""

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
            
        context_text = "\n\n".join([
            f"Context {i+1}: {ctx['document'][:500]}"
            for i, ctx in enumerate(contexts[:5])
        ])
        
        prompt = f"""
        You are a research agent. Analyze the provided contexts and extract key information relevant to the query.
        
        Query: {query}
        
        {context_text}
        
        Provide a research synthesis that:
        1. Identifies key facts and information
        2. Notes any contradictions or gaps
        3. Highlights the most relevant information for answering the query
        
        Research Synthesis:
        """
        
        research = self._call_api([
            {"role": "system", "content": "You are a research agent that synthesizes information."},
            {"role": "user", "content": prompt}
        ])
        
        # Extract key points
        points = [p.strip() for p in research.split('\n') if p.strip() and p.strip()[0] in '0123456789•-']
        
        return {
            'synthesis': research,
            'key_points': points if points else [research],
            'relevant_count': len(contexts)
        }

class AnswerAgent(BaseAgent):
    """Agent responsible for generating answers"""
    
    def generate(self, query: str, contexts: List[Dict]) -> str:
        """Generate an answer based on contexts"""
        if not contexts:
            return "I don't have enough information to answer this question. Please upload relevant documents."
        
        context_text = "\n\n".join([
            f"Source {i+1}: {ctx['document']}"
            for i, ctx in enumerate(contexts[:5])
        ])
        
        prompt = f"""
        You are a knowledgeable assistant. Answer the user's question based on the provided contexts.
        
        Query: {query}
        
        Context:
        {context_text}
        
        Instructions:
        1. Use ONLY information from the provided contexts
        2. If the answer is not in the contexts, clearly state that
        3. Cite the specific source numbers you're using
        4. Provide a comprehensive and accurate answer
        
        Answer:
        """
        
        return self._call_api([
            {"role": "system", "content": "You are a helpful assistant that answers questions based on provided context."},
            {"role": "user", "content": prompt}
        ])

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
        
        context_text = "\n\n".join([
            f"Source {i+1}: {ctx['document']}"
            for i, ctx in enumerate(contexts[:3])
        ])
        
        prompt = f"""
        You are a verification agent. Verify if the answer is supported by the provided contexts.
        
        Answer: {answer}
        
        Context:
        {context_text}
        
        Provide:
        1. Verification status (supported/partially_supported/unsupported)
        2. Confidence score (0-100)
        3. Specific feedback about what is and isn't supported
        
        Format your response as:
        Status: [supported/partially_supported/unsupported]
        Confidence: [score]
        Feedback: [your feedback]
        """
        
        verification = self._call_api([
            {"role": "system", "content": "You are a verification agent that checks fact accuracy."},
            {"role": "user", "content": prompt}
        ])
        
        # Parse verification result
        lines = verification.strip().split('\n')
        status = "unsupported"
        confidence = 0
        feedback = verification
        
        for line in lines:
            if 'Status:' in line:
                status = line.split('Status:')[1].strip().lower()
            elif 'Confidence:' in line:
                try:
                    confidence = int(''.join(filter(str.isdigit, line.split('Confidence:')[1])))
                except:
                    confidence = 50
            elif 'Feedback:' in line:
                feedback = line.split('Feedback:')[1].strip()
        
        return {
            'verified': status in ['supported', 'partially_supported'],
            'status': status,
            'confidence': confidence,
            'feedback': feedback
        }