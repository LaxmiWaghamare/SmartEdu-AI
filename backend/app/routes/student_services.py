from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from ..models import User, Notification, Event, EventRegistration, Marks, Attendance, ChatMessage
from .. import db
from datetime import datetime, date
from sqlalchemy import and_

student_bp = Blueprint('student_services', __name__)

@student_bp.route('/dashboard', methods=['GET'])
@jwt_required()
def get_dashboard_stats():
    """Get basic dashboard statistics for the current user"""
    try:
        user_id = get_jwt_identity()
        user = User.query.get(user_id)
        
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        # Total messages for this user
        total_messages = ChatMessage.query.filter_by(user_id=user_id).count()
        
        # Active events count
        total_events = Event.query.filter_by(is_active=True).count()
        
        # Notifications count for this user (user-specific + broadcast)
        total_notifications = Notification.query.filter(
            (Notification.user_id == user_id) | (Notification.user_id.is_(None))
        ).count()
        
        return jsonify({
            'totalMessages': total_messages,
            'totalEvents': total_events,
            'totalNotifications': total_notifications
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@student_bp.route('/notifications', methods=['GET'])
@jwt_required()
def get_notifications():
    """Get notifications for the current user"""
    try:
        user_id = get_jwt_identity()
        user = User.query.get(user_id)
        
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        # Get pagination parameters
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 20, type=int)
        
        # Get notifications (user-specific and broadcast)
        notifications = Notification.query.filter(
            (Notification.user_id == user_id) | (Notification.user_id.is_(None))
        ).order_by(Notification.created_at.desc()).paginate(page=page, per_page=per_page, error_out=False)
        
        notification_list = []
        for notification in notifications.items:
            notification_list.append(notification.to_dict())
        
        return jsonify({
            'notifications': notification_list,
            'total': notifications.total,
            'pages': notifications.pages,
            'current_page': page,
            'per_page': per_page
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@student_bp.route('/notifications/<int:notification_id>/read', methods=['PUT'])
@jwt_required()
def mark_notification_read(notification_id):
    """Mark notification as read"""
    try:
        user_id = get_jwt_identity()
        user = User.query.get(user_id)
        
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        notification = Notification.query.get(notification_id)
        
        if not notification:
            return jsonify({'error': 'Notification not found'}), 404
        
        # Check if user has access to this notification
        if notification.user_id and notification.user_id != user_id:
            return jsonify({'error': 'Access denied'}), 403
        
        notification.is_read = True
        db.session.commit()
        
        return jsonify({
            'message': 'Notification marked as read',
            'notification': notification.to_dict()
        }), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@student_bp.route('/events', methods=['GET'])
@jwt_required()
def get_events():
    """Get all active events"""
    try:
        user_id = get_jwt_identity()
        user = User.query.get(user_id)
        
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        # Get pagination parameters
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 20, type=int)
        
        # Get active events
        events = Event.query.filter_by(is_active=True).order_by(Event.event_date.asc()).paginate(
            page=page, per_page=per_page, error_out=False
        )
        
        event_list = []
        for event in events.items:
            event_data = event.to_dict()
            # Check if user is registered
            registration = EventRegistration.query.filter_by(
                event_id=event.id, user_id=user_id
            ).first()
            event_data['is_registered'] = registration is not None
            event_list.append(event_data)
        
        return jsonify({
            'events': event_list,
            'total': events.total,
            'pages': events.pages,
            'current_page': page,
            'per_page': per_page
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@student_bp.route('/events/<int:event_id>/register', methods=['POST'])
@jwt_required()
def register_for_event(event_id):
    """Register for an event"""
    try:
        user_id = get_jwt_identity()
        user = User.query.get(user_id)
        
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        event = Event.query.get(event_id)
        
        if not event:
            return jsonify({'error': 'Event not found'}), 404
        
        if not event.is_active:
            return jsonify({'error': 'Event is not active'}), 400
        
        # Check if user is already registered
        existing_registration = EventRegistration.query.filter_by(
            event_id=event_id, user_id=user_id
        ).first()
        
        if existing_registration:
            return jsonify({'error': 'Already registered for this event'}), 400
        
        # Check if event is full
        if event.max_participants and event.current_participants >= event.max_participants:
            return jsonify({'error': 'Event is full'}), 400
        
        # Create registration
        registration = EventRegistration(
            event_id=event_id,
            user_id=user_id
        )
        
        # Update event participant count
        event.current_participants += 1
        
        db.session.add(registration)
        db.session.commit()
        
        return jsonify({
            'message': 'Successfully registered for event',
            'registration': registration.to_dict()
        }), 201
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@student_bp.route('/events/<int:event_id>/unregister', methods=['DELETE'])
@jwt_required()
def unregister_from_event(event_id):
    """Unregister from an event"""
    try:
        user_id = get_jwt_identity()
        user = User.query.get(user_id)
        
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        registration = EventRegistration.query.filter_by(
            event_id=event_id, user_id=user_id
        ).first()
        
        if not registration:
            return jsonify({'error': 'Not registered for this event'}), 404
        
        event = Event.query.get(event_id)
        if event:
            event.current_participants = max(0, event.current_participants - 1)
        
        db.session.delete(registration)
        db.session.commit()
        
        return jsonify({
            'message': 'Successfully unregistered from event'
        }), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@student_bp.route('/marks', methods=['GET'])
@jwt_required()
def get_marks():
    """Get marks for the current user"""
    try:
        user_id = get_jwt_identity()
        user = User.query.get(user_id)
        
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        # Get query parameters
        subject = request.args.get('subject')
        semester = request.args.get('semester')
        academic_year = request.args.get('academic_year')
        
        # Build query
        query = Marks.query.filter_by(user_id=user_id)
        
        if subject:
            query = query.filter_by(subject=subject)
        if semester:
            query = query.filter_by(semester=semester)
        if academic_year:
            query = query.filter_by(academic_year=academic_year)
        
        marks = query.order_by(Marks.created_at.desc()).all()
        
        marks_list = []
        for mark in marks:
            marks_list.append(mark.to_dict())
        
        return jsonify({
            'marks': marks_list,
            'total': len(marks_list)
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@student_bp.route('/attendance', methods=['GET'])
@jwt_required()
def get_attendance():
    """Get attendance for the current user"""
    try:
        user_id = get_jwt_identity()
        user = User.query.get(user_id)
        
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        # Get query parameters
        subject = request.args.get('subject')
        semester = request.args.get('semester')
        academic_year = request.args.get('academic_year')
        start_date = request.args.get('start_date')
        end_date = request.args.get('end_date')
        
        # Build query
        query = Attendance.query.filter_by(user_id=user_id)
        
        if subject:
            query = query.filter_by(subject=subject)
        if semester:
            query = query.filter_by(semester=semester)
        if academic_year:
            query = query.filter_by(academic_year=academic_year)
        if start_date:
            query = query.filter(Attendance.date >= start_date)
        if end_date:
            query = query.filter(Attendance.date <= end_date)
        
        attendance_records = query.order_by(Attendance.date.desc()).all()
        
        attendance_list = []
        for record in attendance_records:
            attendance_list.append(record.to_dict())
        
        # Calculate attendance statistics
        total_days = len(attendance_records)
        present_days = len([r for r in attendance_records if r.status == 'present'])
        attendance_percentage = (present_days / total_days * 100) if total_days > 0 else 0
        
        return jsonify({
            'attendance': attendance_list,
            'total_days': total_days,
            'present_days': present_days,
            'attendance_percentage': round(attendance_percentage, 2)
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500 