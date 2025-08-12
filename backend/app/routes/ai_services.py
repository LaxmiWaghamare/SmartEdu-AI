from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from ..models import User
from ..services.ai_service import AIService
from .. import db

# Optional imports for file processing
try:
    import PyPDF2  # type: ignore
except Exception:
    PyPDF2 = None

try:
    import docx  # type: ignore
except Exception:
    docx = None

import os
from werkzeug.utils import secure_filename

ai_bp = Blueprint('ai_services', __name__)
ai_service = AIService()

ALLOWED_EXTENSIONS = {'txt', 'pdf', 'docx', 'doc'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def extract_text_from_file(file):
    """Extract text from uploaded file"""
    try:
        filename = secure_filename(file.filename)
        file_extension = filename.rsplit('.', 1)[1].lower()
        
        if file_extension == 'pdf':
            if PyPDF2 is None:
                return None
            # Handle PDF
            pdf_reader = PyPDF2.PdfReader(file)
            text = ""
            for page in pdf_reader.pages:
                text += page.extract_text() + "\n"
            return text
        
        elif file_extension in ['docx', 'doc']:
            if docx is None:
                return None
            # Handle Word documents
            doc = docx.Document(file)
            text = ""
            for paragraph in doc.paragraphs:
                text += paragraph.text + "\n"
            return text
        
        elif file_extension == 'txt':
            # Handle text files
            return file.read().decode('utf-8')
        
        else:
            return None
            
    except Exception:
        return None

@ai_bp.route('/notes', methods=['POST'])
@jwt_required()
def generate_notes():
    """Generate notes from uploaded content or text"""
    try:
        user_id = get_jwt_identity()
        user = User.query.get(user_id)
        
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        content = ""
        file_type = "text"
        
        # Check if file is uploaded
        if 'file' in request.files:
            file = request.files['file']
            if file.filename == '':
                return jsonify({'error': 'No file selected'}), 400
            
            if not allowed_file(file.filename):
                return jsonify({'error': 'Invalid file type. Allowed: PDF, DOCX, DOC, TXT'}), 400
            
            content = extract_text_from_file(file)
            if not content:
                return jsonify({'error': 'Failed to extract text from file'}), 400
            
            file_type = file.filename.rsplit('.', 1)[1].lower()
        
        # Check if text content is provided
        elif request.get_json() and request.get_json().get('content'):
            content = request.get_json()['content']
        else:
            return jsonify({'error': 'Either file or content is required'}), 400
        
        # Generate notes
        notes = ai_service.generate_notes(content, file_type)
        
        return jsonify({
            'message': 'Notes generated successfully',
            'notes': notes,
            'file_type': file_type
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@ai_bp.route('/quiz', methods=['POST'])
@jwt_required()
def generate_quiz():
    """Generate quiz questions from content"""
    try:
        user_id = get_jwt_identity()
        user = User.query.get(user_id)
        
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        content = ""
        
        # Check if file is uploaded
        if 'file' in request.files:
            file = request.files['file']
            if file.filename == '':
                return jsonify({'error': 'No file selected'}), 400
            
            if not allowed_file(file.filename):
                return jsonify({'error': 'Invalid file type. Allowed: PDF, DOCX, DOC, TXT'}), 400
            
            content = extract_text_from_file(file)
            if not content:
                return jsonify({'error': 'Failed to extract text from file'}), 400
        
        # Check if text content is provided
        elif request.get_json() and request.get_json().get('content'):
            content = request.get_json()['content']
        else:
            return jsonify({'error': 'Either file or content is required'}), 400
        
        # Get number of questions
        num_questions = request.get_json().get('num_questions', 5) if request.get_json() else 5
        
        # Generate quiz
        quiz_questions = ai_service.generate_quiz(content, num_questions)
        
        return jsonify({
            'message': 'Quiz generated successfully',
            'questions': quiz_questions,
            'total_questions': len(quiz_questions)
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@ai_bp.route('/qa', methods=['POST'])
@jwt_required()
def academic_qa():
    """Answer academic questions"""
    try:
        user_id = get_jwt_identity()
        user = User.query.get(user_id)
        
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        data = request.get_json()
        
        if not data.get('question'):
            return jsonify({'error': 'Question is required'}), 400
        
        question = data['question']
        subject = data.get('subject', 'general')
        
        # Generate answer
        answer = ai_service.academic_qa(question, subject)
        
        return jsonify({
            'message': 'Answer generated successfully',
            'question': question,
            'answer': answer,
            'subject': subject
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@ai_bp.route('/syllabus', methods=['POST'])
@jwt_required()
def summarize_syllabus():
    """Summarize syllabus content"""
    try:
        user_id = get_jwt_identity()
        user = User.query.get(user_id)
        
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        content = ""
        
        # Check if file is uploaded
        if 'file' in request.files:
            file = request.files['file']
            if file.filename == '':
                return jsonify({'error': 'No file selected'}), 400
            
            if not allowed_file(file.filename):
                return jsonify({'error': 'Invalid file type. Allowed: PDF, DOCX, DOC, TXT'}), 400
            
            content = extract_text_from_file(file)
            if not content:
                return jsonify({'error': 'Failed to extract text from file'}), 400
        
        # Check if text content is provided
        elif request.get_json() and request.get_json().get('content'):
            content = request.get_json()['content']
        else:
            return jsonify({'error': 'Either file or content is required'}), 400
        
        # Generate syllabus summary
        summary = ai_service.summarize_syllabus(content)
        
        return jsonify({
            'message': 'Syllabus summarized successfully',
            'summary': summary
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500 