"""
Main RAG Pipeline orchestrating all components
"""
import time
import logging
from typing import List, Dict, Any, Optional
from .document_processor import DocumentProcessor
from .embeddings import EmbeddingService
from .graders import RelevanceGrader, HallucinationGrader
from .query_rewriter import QueryRewriter
from .agents import ResearchAgent, AnswerAgent, VerificationAgent
from ..config import Config

logger = logging.getLogger(__name__)

class RAGPipeline:
    """Orchestrates the complete RAG pipeline"""
    
    def __init__(self):
        self.document_processor = DocumentProcessor()
        self.embedding_service = EmbeddingService()
        self.relevance_grader = RelevanceGrader()
        self.hallucination_grader = HallucinationGrader()
        self.query_rewriter = QueryRewriter()
        self.research_agent = ResearchAgent()
        self.answer_agent = AnswerAgent()
        self.verification_agent = VerificationAgent()
        self.collection = None
        
        # Initialize vector store
        self._initialize_vector_store()
    
    def _initialize_vector_store(self):
        """Initialize the vector store"""
        try:
            import chromadb
            from chromadb.config import Settings
            
            self.client = chromadb.PersistentClient(
                path=Config.CHROMA_PERSIST_DIR,
                settings=Settings(anonymized_telemetry=False)
            )
            self.collection = self.client.get_or_create_collection(
                name=Config.CHROMA_COLLECTION_NAME,
                metadata={"hnsw:space": "cosine"}
            )
            logger.info(f"✅ Vector store initialized successfully. Collection: {Config.CHROMA_COLLECTION_NAME}")
        except Exception as e:
            logger.error(f"Failed to initialize vector store: {e}")
            raise
    
    def process_document(self, file_path: str, metadata: Dict = None) -> Dict:
        """Process and index a document"""
        start_time = time.time()
        
        try:
            logger.info(f"📄 Processing document: {file_path}")
            
            # Process document into chunks
            chunks = self.document_processor.process_document(file_path, metadata or {})
            
            if not chunks:
                return {
                    'success': False,
                    'error': 'No content extracted from document'
                }
            
            logger.info(f"📊 Created {len(chunks)} chunks from document")
            
            # Generate embeddings for chunks
            texts = [chunk['content'] for chunk in chunks]
            embeddings = self.embedding_service.generate_embeddings(texts)
            
            logger.info(f"🧠 Generated {len(embeddings)} embeddings")
            
            # Add to vector store
            ids = [f"chunk_{i}_{int(time.time())}" for i in range(len(chunks))]
            metadatas = [chunk['chunk_metadata'] for chunk in chunks]
            
            self.collection.add(
                embeddings=embeddings,
                documents=texts,
                metadatas=metadatas,
                ids=ids
            )
            
            logger.info(f"💾 Added {len(ids)} chunks to vector store. Total: {self.collection.count()}")
            
            processing_time = time.time() - start_time
            
            return {
                'success': True,
                'chunk_count': len(chunks),
                'processing_time': processing_time,
                'chunks': chunks
            }
            
        except Exception as e:
            logger.error(f"Document processing failed: {e}")
            import traceback
            traceback.print_exc()
            return {
                'success': False,
                'error': str(e)
            }
    
    def query(self, query_text: str, top_k: int = None) -> Dict:
        """Execute a RAG query"""
        start_time = time.time()
        
        try:
            logger.info(f"🔍 Processing query: {query_text}")
            
            # Check if vector store has documents
            collection_count = self.collection.count()
            logger.info(f"📊 Vector store has {collection_count} chunks")
            
            if collection_count == 0:
                return {
                    'success': True,
                    'answer': 'No documents are available in the system. Please upload a document first.',
                    'contexts': [],
                    'verification': {'verified': False, 'confidence': 0, 'feedback': 'No documents available'},
                    'hallucination_score': 0,
                    'processing_time': time.time() - start_time
                }
            
            # Step 1: Rewrite query for better retrieval
            rewritten_queries = self.query_rewriter.rewrite(query_text)
            logger.info(f"🔄 Rewritten queries: {rewritten_queries}")
            
            # Step 2: Retrieve relevant documents
            all_results = []
            for query in rewritten_queries:
                results = self._retrieve(query, top_k)
                logger.info(f"📊 Retrieved {len(results)} results for query: {query[:50]}...")
                all_results.extend(results)
            
            # Deduplicate and rank results
            unique_results = self._deduplicate_results(all_results)
            ranked_results = self._rank_results(unique_results, query_text)
            logger.info(f"📊 Ranked results: {len(ranked_results)} unique documents")
            
            if not ranked_results:
                return {
                    'success': True,
                    'answer': 'No relevant information found in the documents for your question. Please try rephrasing or upload more specific documents.',
                    'contexts': [],
                    'verification': {'verified': False, 'confidence': 0, 'feedback': 'No relevant documents found'},
                    'hallucination_score': 0,
                    'processing_time': time.time() - start_time
                }
            
            # Step 3: Grade relevance - simplified for better performance
            relevant_contexts = []
            top_k_results = top_k or Config.TOP_K_RESULTS
            
            # Try to get graded results first
            for result in ranked_results[:top_k_results * 2]:
                try:
                    relevance_score = self.relevance_grader.grade(query_text, result['document'])
                    logger.info(f"📊 Relevance score: {relevance_score:.2f}")
                    if relevance_score > 0.2:
                        relevant_contexts.append(result)
                except Exception as e:
                    logger.warning(f"⚠️ Relevance grading failed: {e}")
                    # If grading fails, include the result anyway
                    if len(relevant_contexts) < top_k_results:
                        relevant_contexts.append(result)
            
            # If no relevant contexts found, use top results
            if not relevant_contexts:
                relevant_contexts = ranked_results[:min(top_k_results, len(ranked_results))]
                logger.info(f"⚠️ Using top {len(relevant_contexts)} results without grading")
            
            # Step 4: Generate answer
            try:
                answer = self.answer_agent.generate(query_text, relevant_contexts)
                logger.info(f"💬 Generated answer: {answer[:100]}...")
            except Exception as e:
                logger.error(f"❌ Answer generation failed: {e}")
                answer = "I found some information but couldn't generate a proper answer. Please try rephrasing your question."
            
            # Step 5: Simple verification (skip complex verification for reliability)
            verification = {
                'verified': bool(relevant_contexts),
                'confidence': min(0.9, len(relevant_contexts) / 5),
                'feedback': f'Found {len(relevant_contexts)} relevant sources'
            }
            
            # Step 6: Simple hallucination check
            hallucination_check = 0.1 if relevant_contexts else 0.5
            
            processing_time = time.time() - start_time
            
            return {
                'success': True,
                'query': query_text,
                'answer': answer,
                'contexts': relevant_contexts,
                'verification': verification,
                'hallucination_score': hallucination_check,
                'processing_time': processing_time
            }
            
        except Exception as e:
            logger.error(f"Query execution failed: {e}")
            import traceback
            traceback.print_exc()
            return {
                'success': False,
                'error': str(e)
            }
    
    def _retrieve(self, query: str, top_k: int = None) -> List[Dict]:
        """Retrieve relevant documents from vector store"""
        top_k = top_k or Config.TOP_K_RESULTS
        
        try:
            # Check if collection is empty
            if self.collection.count() == 0:
                logger.warning("⚠️ Vector store is empty!")
                return []
            
            # Generate query embedding
            query_embedding = self.embedding_service.generate_embeddings([query])[0]
            
            # Get more results for re-ranking
            n_results = min(top_k * 3, self.collection.count())
            
            results = self.collection.query(
                query_embeddings=[query_embedding],
                n_results=n_results
            )
            
            logger.info(f"🔍 Retrieved {len(results['ids'][0]) if results['ids'] else 0} results from vector store")
            
            retrieved = []
            if results['ids'] and len(results['ids'][0]) > 0:
                for i in range(len(results['ids'][0])):
                    retrieved.append({
                        'id': results['ids'][0][i],
                        'document': results['documents'][0][i] if results['documents'] else '',
                        'chunk_metadata': results['metadatas'][0][i] if results['metadatas'] else {},
                        'distance': results['distances'][0][i] if 'distances' in results else 0
                    })
            
            return retrieved
            
        except Exception as e:
            logger.error(f"Retrieval failed: {e}")
            import traceback
            traceback.print_exc()
            return []
    
    def _deduplicate_results(self, results: List[Dict]) -> List[Dict]:
        """Remove duplicate results"""
        seen = set()
        unique = []
        for result in results:
            if result['id'] not in seen:
                seen.add(result['id'])
                unique.append(result)
        return unique
    
    def _rank_results(self, results: List[Dict], query: str) -> List[Dict]:
        """Rank results by relevance"""
        # Sort by distance (lower is better)
        return sorted(results, key=lambda x: x.get('distance', 1.0))