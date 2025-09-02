from flask import Blueprint

# First define the blueprints
users_bp = Blueprint("users", __name__)
marketplace_bp = Blueprint("marketplace", __name__)
reminders_bp = Blueprint("reminders", __name__)
prices_bp = Blueprint("prices", __name__)
tips_bp = Blueprint("tips", __name__)
subscriptions_bp = Blueprint("subscriptions", __name__)


from . import users, marketplace, reminders, auth, prices, tips, subscriptions

__all__ = ['users_bp', 'marketplace_bp', 'reminders_bp', 'prices_bp', 'tips_bp', 'subscriptions_bp']
