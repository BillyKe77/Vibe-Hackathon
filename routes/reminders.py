from . import reminders_bp
from flask import jsonify, request
from models import db, Reminder

@reminders_bp.route('/', methods=['GET'])
def get_reminders():
    """Get all reminders"""
    reminders = Reminder.query.all()
    return jsonify([{
        'id': reminder.id,
        'title': reminder.title,
        'description': reminder.description,
        'reminder_date': reminder.reminder_date.isoformat(),
        'is_completed': reminder.is_completed,
        'category': reminder.category,
        'priority': reminder.priority
    } for reminder in reminders]), 200

@reminders_bp.route('/<int:reminder_id>', methods=['GET'])
def get_reminder(reminder_id):
    """Get a specific reminder by ID"""
    reminder = Reminder.query.get_or_404(reminder_id)
    return jsonify({
        'id': reminder.id,
        'title': reminder.title,
        'description': reminder.description,
        'reminder_date': reminder.reminder_date.isoformat(),
        'is_completed': reminder.is_completed,
        'category': reminder.category,
        'priority': reminder.priority
    }), 200
@reminders_bp.route('/', methods=['POST'])
def create_reminder():
    """Create reminder (premium only)"""
    data = request.get_json()
    user_id = data.get("user_id")
    from models.user import User
    user = User.query.get_or_404(user_id)

    if not user.check_subscription():
        return jsonify({"error": "Premium subscription required for reminders"}), 403

    reminder = Reminder(
        title=data["title"],
        description=data.get("description"),
        reminder_date=data["reminder_date"],
        category=data.get("category"),
        priority=data.get("priority", "normal"),
        user_id=user.id
    )
    db.session.add(reminder)
    db.session.commit()
    return jsonify({"message": "Reminder created", "id": reminder.id}), 201


