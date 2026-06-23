"""
REST API routes
"""
import os
import json
import uuid
from flask import Blueprint, request, jsonify, current_app
from werkzeug.utils import secure_filename
import hashlib
from datetime import datetime

from ..database import db
from ..models import Document, DocumentChunk, Analysis, Session
from ..rag import RAGPipeline
from ..config import Config

# Create blueprint FIRST
api_bp = Blueprint('api', __name__)

# Initialize RAG pipeline
rag_pipeline = RAGPipeline()

def allowed_file(filename):
    """Check if file extension is allowed"""
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in Config.ALLOWED_EXTENSIONS

# Then use the decorators AFTER api_bp is defined
@api_bp.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.utcnow().isoformat()
    })

@api_bp.route('/documents', methods=['GET'])
def list_documents():
    """List all documents"""
    documents = Document.query.order_by(Document.created_at.desc()).all()
    return jsonify({
        'documents': [doc.to_dict() for doc in documents],
        'count': len(documents)
    })

@api_bp.route('/documents/upload', methods=['POST'])
def upload_document():
    """Upload and process a document"""
    if 'file' not in request.files:
        return jsonify({'error': 'No file provided'}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    
    if not allowed_file(file.filename):
        return jsonify({'error': 'File type not allowed'}), 400
    
    try:
        # Save file
        filename = secure_filename(file.filename)
        file_path = os.path.join(Config.UPLOAD_FOLDER, filename)
        os.makedirs(Config.UPLOAD_FOLDER, exist_ok=True)
        file.save(file_path)
        
        # Calculate content hash
        with open(file_path, 'rb') as f:
            content_hash = hashlib.md5(f.read()).hexdigest()
        
        # Check if document already exists
        existing = Document.query.filter_by(content_hash=content_hash).first()
        if existing:
            os.remove(file_path)
            return jsonify({
                'error': 'Document already exists',
                'document': existing.to_dict()
            }), 409
        
        # Create document record
        document = Document(
            filename=filename,
            file_path=file_path,
            file_type=file.filename.rsplit('.', 1)[1].lower(),
            file_size=os.path.getsize(file_path),
            content_hash=content_hash,
            status='processing'
        )
        db.session.add(document)
        db.session.commit()
        
        # Process document with RAG pipeline
        metadata = {
            'filename': filename,
            'file_type': document.file_type,
            'file_size': document.file_size,
            'upload_date': datetime.utcnow().isoformat()
        }
        
        result = rag_pipeline.process_document(file_path, metadata)
        
        if result['success']:
            # Save chunks to database
            for chunk_data in result['chunks']:
                chunk = DocumentChunk(
                    document_id=document.id,
                    chunk_index=chunk_data['chunk_index'],
                    content=chunk_data['content'],
                    chunk_metadata=chunk_data['chunk_metadata']
                )
                db.session.add(chunk)
            
            document.status = 'processed'
            db.session.commit()
            
            return jsonify({
                'success': True,
                'document': document.to_dict(),
                'chunks': result['chunk_count'],
                'processing_time': result['processing_time']
            })
        else:
            document.status = 'failed'
            db.session.commit()
            return jsonify({'error': result.get('error', 'Processing failed')}), 500
            
    except Exception as e:
        db.session.rollback()
        if os.path.exists(file_path):
            os.remove(file_path)
        return jsonify({'error': str(e)}), 500

@api_bp.route('/documents/<int:doc_id>', methods=['GET'])
def get_document(doc_id):
    """Get document details"""
    document = Document.query.get_or_404(doc_id)
    chunks = DocumentChunk.query.filter_by(document_id=doc_id).all()
    
    return jsonify({
        'document': document.to_dict(),
        'chunks': [chunk.to_dict() for chunk in chunks]
    })

@api_bp.route('/documents/<int:doc_id>', methods=['DELETE'])
def delete_document(doc_id):
    """Delete a document"""
    document = Document.query.get_or_404(doc_id)
    
    try:
        # Delete file from storage
        if os.path.exists(document.file_path):
            os.remove(document.file_path)
        
        # Delete from vector store
        chunks = DocumentChunk.query.filter_by(document_id=doc_id).all()
        for chunk in chunks:
            try:
                rag_pipeline.collection.delete(ids=[chunk.embedding_id])
            except:
                pass
        
        # Delete from database
        db.session.delete(document)
        db.session.commit()
        
        return jsonify({'success': True, 'message': 'Document deleted'})
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@api_bp.route('/query', methods=['POST'])
def query_documents():
    """Query documents with RAG"""
    data = request.get_json()
    
    if not data or 'query' not in data:
        return jsonify({'error': 'Query text required'}), 400
    
    query_text = data['query']
    top_k = data.get('top_k', Config.TOP_K_RESULTS)
    
    try:
        # Execute RAG query
        result = rag_pipeline.query(query_text, top_k)
        
        if result['success']:
            # Save analysis record
            analysis = Analysis(
                document_id=0,  # For now, not tied to specific document
                query=query_text,
                response=result['answer'],
                context=result['contexts'][:5] if result['contexts'] else [],
                confidence_score=1 - result.get('hallucination_score', 0),
                processing_time=result['processing_time']
            )
            db.session.add(analysis)
            db.session.commit()
            
            return jsonify(result)
        else:
            return jsonify({'error': result.get('error', 'Query failed')}), 500
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_bp.route('/sessions', methods=['POST'])
def create_session():
    """Create a new session"""
    session_id = str(uuid.uuid4())
    session = Session(
        session_id=session_id,
        data={'created_at': datetime.utcnow().isoformat()}
    )
    db.session.add(session)
    db.session.commit()
    
    return jsonify({
        'session_id': session_id,
        'created_at': session.created_at.isoformat()
    })

@api_bp.route('/sessions/<session_id>', methods=['GET'])
def get_session(session_id):
    """Get session data"""
    session = Session.query.filter_by(session_id=session_id).first_or_404()
    return jsonify(session.to_dict())

@api_bp.route('/sessions/<session_id>', methods=['PUT'])
def update_session(session_id):
    """Update session data"""
    session = Session.query.filter_by(session_id=session_id).first_or_404()
    data = request.get_json()
    
    if data:
        session.data.update(data)
        session.updated_at = datetime.utcnow()
        db.session.commit()
    
    return jsonify(session.to_dict())

# ============== FIXED ANALYSES ENDPOINTS ==============

@api_bp.route('/analyses', methods=['GET'])
def get_analyses():
    """Get analysis history with error handling"""
    try:
        limit = request.args.get('limit', 50, type=int)
        analyses = Analysis.query.order_by(Analysis.created_at.desc()).limit(limit).all()
        
        return jsonify({
            'analyses': [analysis.to_dict() for analysis in analyses],
            'count': len(analyses)
        })
    except Exception as e:
        print(f"❌ Error in get_analyses: {e}")
        import traceback
        traceback.print_exc()
        # Return empty array instead of error to prevent frontend breaking
        return jsonify({
            'analyses': [],
            'count': 0
        })

@api_bp.route('/analyses/<int:analysis_id>', methods=['GET'])
def get_analysis(analysis_id):
    """Get specific analysis with error handling"""
    try:
        analysis = Analysis.query.get_or_404(analysis_id)
        return jsonify(analysis.to_dict())
    except Exception as e:
        print(f"❌ Error in get_analysis: {e}")
        return jsonify({'error': str(e)}), 404

@api_bp.route('/analyses/<int:analysis_id>', methods=['DELETE'])
def delete_analysis(analysis_id):
    """Delete analysis with error handling"""
    try:
        analysis = Analysis.query.get_or_404(analysis_id)
        db.session.delete(analysis)
        db.session.commit()
        return jsonify({'success': True, 'message': 'Analysis deleted'})
    except Exception as e:
        db.session.rollback()
        print(f"❌ Error in delete_analysis: {e}")
        return jsonify({'error': str(e)}), 500