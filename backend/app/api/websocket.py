"""
WebSocket handlers for real-time communication
"""
import json
import logging
from flask import request
from flask_socketio import emit, join_room, leave_room
from .. import socketio
from ..rag import RAGPipeline
from ..database import db
from ..models import Analysis
from datetime import datetime

logger = logging.getLogger(__name__)
rag_pipeline = RAGPipeline()

@socketio.on('connect')
def handle_connect():
    """Handle client connection"""
    logger.info(f"Client connected: {request.sid}")
    emit('connected', {'status': 'connected', 'sid': request.sid})

@socketio.on('disconnect')
def handle_disconnect():
    """Handle client disconnection"""
    logger.info(f"Client disconnected: {request.sid}")

@socketio.on('join_room')
def handle_join_room(data):
    """Join a room for session-based communication"""
    room = data.get('room')
    if room:
        join_room(room)
        emit('room_joined', {'room': room})

@socketio.on('leave_room')
def handle_leave_room(data):
    """Leave a room"""
    room = data.get('room')
    if room:
        leave_room(room)
        emit('room_left', {'room': room})

@socketio.on('query')
def handle_query(data):
    """Handle query with real-time updates"""
    room = data.get('room')
    query_text = data.get('query')
    top_k = data.get('top_k', 5)
    
    if not query_text:
        emit('error', {'message': 'Query text required'}, room=room)
        return
    
    try:
        # Send processing started event
        emit('processing', {'status': 'started', 'query': query_text}, room=room)
        
        # Execute RAG query
        result = rag_pipeline.query(query_text, top_k)
        
        if result['success']:
            # Send results with real-time updates
            emit('contexts_found', {
                'count': len(result.get('contexts', [])),
                'contexts': result.get('contexts', [])[:3]
            }, room=room)
            
            emit('answer_generated', {
                'answer': result['answer'],
                'confidence': 1 - result.get('hallucination_score', 0)
            }, room=room)
            
            # Save analysis
            analysis = Analysis(
                document_id=0,
                query=query_text,
                response=result['answer'],
                context=result.get('contexts', [])[:5],
                confidence_score=1 - result.get('hallucination_score', 0),
                processing_time=result['processing_time']
            )
            db.session.add(analysis)
            db.session.commit()
            
            # Send completion event
            emit('complete', {
                'success': True,
                'result': result,
                'analysis_id': analysis.id
            }, room=room)
            
        else:
            emit('error', {
                'message': result.get('error', 'Query failed')
            }, room=room)
            
    except Exception as e:
        logger.error(f"WebSocket query failed: {e}")
        emit('error', {'message': str(e)}, room=room)

@socketio.on('upload_progress')
def handle_upload_progress(data):
    """Handle file upload progress updates"""
    room = data.get('room')
    progress = data.get('progress', 0)
    status = data.get('status', 'uploading')
    
    emit('upload_update', {
        'progress': progress,
        'status': status
    }, room=room)

@socketio.on('chat_message')
def handle_chat_message(data):
    """Handle chat messages"""
    room = data.get('room')
    message = data.get('message')
    sender = data.get('sender', 'user')
    
    if message:
        # Echo message back to room
        emit('chat_response', {
            'message': message,
            'sender': sender,
            'timestamp': datetime.utcnow().isoformat()
        }, room=room)