from flask import Blueprint, request, jsonify
from models import db
from models.user import User

subscriptions_bp = Blueprint("subscriptions", __name__)

@subscriptions_bp.route('/upgrade', methods=['POST'])
def upgrade_subscription():
    """Upgrade a user to premium subscription"""
    data = request.get_json()
    user_id = data.get("user_id")
    days = data.get("days", 30)

    user = User.query.get_or_404(user_id)
    user.activate_subscription(days)
    db.session.commit()

    return jsonify({
        "message": f"User {user.username} upgraded to premium",
        "subscription_end": user.subscription_end.isoformat()
    }), 200
