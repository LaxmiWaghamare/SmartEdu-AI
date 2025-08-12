from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from ..models import User, UserRole, ChatMessage, Notification, Event, Marks, Attendance
from .. import db
from datetime import datetime, timedelta
from sqlalchemy import func

admin_bp = Blueprint('admin', __name__)

def admin_required(f):
    """Decorator to check if user is admin"""
    from functools import wraps
    
    @wraps(f)
    def decorated_function(*args, **kwargs):
        user_id = get_jwt_identity()
        user = User.query.get(user_id)
        
        if not user or user.role != UserRole.ADMIN:
            return jsonify({'error': 'Admin access required'}), 403
        
        return f(*args, **kwargs)
    
    return decorated_function

@admin_bp.route('/users', methods=['GET'])
@jwt_required()
@admin_required
def get_users():
    """Get all users (admin only)"""
    try:
        # Get pagination parameters
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 20, type=int)
        role = request.args.get('role')
        search = request.args.get('search')
        
        # Build query
        query = User.query
        
        if role:
            query = query.filter_by(role=UserRole(role))
        
        if search:
            query = query.filter(
                (User.username.contains(search)) |
                (User.email.contains(search)) |
                (User.first_name.contains(search)) |
                (User.last_name.contains(search))
            )
        
        users = query.order_by(User.created_at.desc()).paginate(
            page=page, per_page=per_page, error_out=False
        )
        
        user_list = []
        for user in users.items:
            user_list.append(user.to_dict())
        
        return jsonify({
            'users': user_list,
            'total': users.total,
            'pages': users.pages,
            'current_page': page,
            'per_page': per_page
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@admin_bp.route('/users/<int:user_id>', methods=['GET'])
@jwt_required()
@admin_required
def get_user(user_id):
    """Get specific user details (admin only)"""
    try:
        user = User.query.get(user_id)
        
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        return jsonify({
            'user': user.to_dict()
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@admin_bp.route('/users/<int:user_id>', methods=['PUT'])
@jwt_required()
@admin_required
def update_user(user_id):
    """Update user (admin only)"""
    try:
        user = User.query.get(user_id)
        
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        data = request.get_json()
        
        # Update allowed fields
        allowed_fields = ['first_name', 'last_name', 'email', 'role', 'department', 'year_of_study', 'phone', 'is_active']
        for field in allowed_fields:
            if field in data:
                if field == 'role':
                    setattr(user, field, UserRole(data[field]))
                else:
                    setattr(user, field, data[field])
        
        user.updated_at = datetime.utcnow()
        db.session.commit()
        
        return jsonify({
            'message': 'User updated successfully',
            'user': user.to_dict()
        }), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@admin_bp.route('/users/<int:user_id>', methods=['DELETE'])
@jwt_required()
@admin_required
def delete_user(user_id):
    """Delete user (admin only)"""
    try:
        user = User.query.get(user_id)
        
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        # Check if trying to delete self
        current_user_id = get_jwt_identity()
        if user_id == current_user_id:
            return jsonify({'error': 'Cannot delete your own account'}), 400
        
        db.session.delete(user)
        db.session.commit()
        
        return jsonify({
            'message': 'User deleted successfully'
        }), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@admin_bp.route('/notifications', methods=['POST'])
@jwt_required()
@admin_required
def create_notification():
    """Create notification (admin only)"""
    try:
        data = request.get_json()
        
        if not data.get('title') or not data.get('message'):
            return jsonify({'error': 'Title and message are required'}), 400
        
        notification = Notification(
            title=data['title'],
            message=data['message'],
            notification_type=data.get('notification_type', 'general'),
            user_id=data.get('user_id')  # Null for broadcast
        )
        
        db.session.add(notification)
        db.session.commit()
        
        return jsonify({
            'message': 'Notification created successfully',
            'notification': notification.to_dict()
        }), 201
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@admin_bp.route('/events', methods=['POST'])
@jwt_required()
@admin_required
def create_event():
    """Create event (admin only)"""
    try:
        data = request.get_json()
        
        required_fields = ['title', 'description', 'event_date']
        for field in required_fields:
            if not data.get(field):
                return jsonify({'error': f'{field} is required'}), 400
        
        event = Event(
            title=data['title'],
            description=data['description'],
            event_date=datetime.fromisoformat(data['event_date']),
            location=data.get('location'),
            event_type=data.get('event_type', 'general'),
            max_participants=data.get('max_participants')
        )
        
        db.session.add(event)
        db.session.commit()
        
        return jsonify({
            'message': 'Event created successfully',
            'event': event.to_dict()
        }), 201
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@admin_bp.route('/stats', methods=['GET'])
@jwt_required()
@admin_required
def get_stats():
    """Get usage statistics (admin only)"""
    try:
        # Get date range
        days = request.args.get('days', 30, type=int)
        start_date = datetime.utcnow() - timedelta(days=days)
        
        # User statistics
        total_users = User.query.count()
        active_users = User.query.filter_by(is_active=True).count()
        users_by_role = db.session.query(User.role, func.count(User.id)).group_by(User.role).all()
        
        # Chat statistics
        total_messages = ChatMessage.query.count()
        recent_messages = ChatMessage.query.filter(ChatMessage.created_at >= start_date).count()
        
        # Event statistics
        total_events = Event.query.count()
        active_events = Event.query.filter_by(is_active=True).count()
        
        # Notification statistics
        total_notifications = Notification.query.count()
        unread_notifications = Notification.query.filter_by(is_read=False).count()
        
        # Daily activity (last 7 days)
        daily_activity = []
        for i in range(7):
            date = datetime.utcnow() - timedelta(days=i)
            start_of_day = date.replace(hour=0, minute=0, second=0, microsecond=0)
            end_of_day = start_of_day + timedelta(days=1)
            
            daily_messages = ChatMessage.query.filter(
                ChatMessage.created_at >= start_of_day,
                ChatMessage.created_at < end_of_day
            ).count()
            
            daily_activity.append({
                'date': start_of_day.date().isoformat(),
                'messages': daily_messages
            })
        
        return jsonify({
            'user_stats': {
                'total_users': total_users,
                'active_users': active_users,
                'users_by_role': dict(users_by_role)
            },
            'chat_stats': {
                'total_messages': total_messages,
                'recent_messages': recent_messages
            },
            'event_stats': {
                'total_events': total_events,
                'active_events': active_events
            },
            'notification_stats': {
                'total_notifications': total_notifications,
                'unread_notifications': unread_notifications
            },
            'daily_activity': daily_activity
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500 