from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from ..models import User, ChatMessage
from ..services.ai_service import AIService
from .. import db
from datetime import datetime
import speech_recognition as sr
import pyttsx3
import io
import base64

chat_bp = Blueprint('chat', __name__)
ai_service = AIService()

@chat_bp.route('/send', methods=['POST'])
@jwt_required()
def send_message():
    """Send a message to the chatbot"""
    try:
        user_id = get_jwt_identity()
        user = User.query.get(user_id)
        
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        data = request.get_json()
        
        if not data.get('message'):
            return jsonify({'error': 'Message is required'}), 400
        
        message = data['message']
        message_type = data.get('type', 'text')
        
        # Get chat history for context
        recent_messages = ChatMessage.query.filter_by(user_id=user_id).order_by(ChatMessage.created_at.desc()).limit(5).all()
        context = []
        
        for msg in reversed(recent_messages):
            context.append({
                'is_user': True,
                'content': msg.message
            })
            context.append({
                'is_user': False,
                'content': msg.response
            })
        
        # Generate AI response
        ai_response = ai_service.generate_chat_response(message, context)
        
        # Save chat message
        chat_message = ChatMessage(
            user_id=user_id,
            message=message,
            response=ai_response,
            message_type=message_type
        )
        
        db.session.add(chat_message)
        db.session.commit()
        
        return jsonify({
            'message': 'Message sent successfully',
            'response': ai_response,
            'chat_id': chat_message.id,
            'timestamp': chat_message.created_at.isoformat()
        }), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@chat_bp.route('/history', methods=['GET'])
@jwt_required()
def get_chat_history():
    """Get chat history for the current user"""
    try:
        user_id = get_jwt_identity()
        user = User.query.get(user_id)
        
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        # Get pagination parameters
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 20, type=int)
        
        # Get chat messages
        messages = ChatMessage.query.filter_by(user_id=user_id)\
            .order_by(ChatMessage.created_at.desc())\
            .paginate(page=page, per_page=per_page, error_out=False)
        
        chat_history = []
        for message in messages.items:
            chat_history.append({
                'id': message.id,
                'message': message.message,
                'response': message.response,
                'message_type': message.message_type,
                'timestamp': message.created_at.isoformat()
            })
        
        return jsonify({
            'messages': chat_history,
            'total': messages.total,
            'pages': messages.pages,
            'current_page': page,
            'per_page': per_page
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@chat_bp.route('/voice', methods=['POST'])
@jwt_required()
def voice_interaction():
    """Handle voice-based interaction"""
    try:
        user_id = get_jwt_identity()
        user = User.query.get(user_id)
        
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        # Check if audio file is provided
        if 'audio' not in request.files:
            return jsonify({'error': 'Audio file is required'}), 400
        
        audio_file = request.files['audio']
        
        if audio_file.filename == '':
            return jsonify({'error': 'No audio file selected'}), 400
        
        # Convert speech to text
        recognizer = sr.Recognizer()
        
        try:
            with sr.AudioFile(audio_file) as source:
                audio_data = recognizer.record(source)
                text = recognizer.recognize_google(audio_data)
        except Exception as e:
            return jsonify({'error': f'Speech recognition failed: {str(e)}'}), 400
        
        # Generate AI response
        ai_response = ai_service.generate_chat_response(text)
        
        # Save chat message
        chat_message = ChatMessage(
            user_id=user_id,
            message=text,
            response=ai_response,
            message_type='voice'
        )
        
        db.session.add(chat_message)
        db.session.commit()
        
        # Convert response to speech (optional)
        try:
            engine = pyttsx3.init()
            engine.say(ai_response)
            engine.runAndWait()
        except:
            pass  # Speech synthesis is optional
        
        return jsonify({
            'message': 'Voice message processed successfully',
            'transcribed_text': text,
            'response': ai_response,
            'chat_id': chat_message.id,
            'timestamp': chat_message.created_at.isoformat()
        }), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@chat_bp.route('/clear', methods=['DELETE'])
@jwt_required()
def clear_chat_history():
    """Clear chat history for the current user"""
    try:
        user_id = get_jwt_identity()
        user = User.query.get(user_id)
        
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        # Delete all chat messages for the user
        ChatMessage.query.filter_by(user_id=user_id).delete()
        db.session.commit()
        
        return jsonify({
            'message': 'Chat history cleared successfully'
        }), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500 