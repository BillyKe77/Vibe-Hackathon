from . import db
from datetime import datetime

class User(db.Model):
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    first_name = db.Column(db.String(50), nullable=True)
    last_name = db.Column(db.String(50), nullable=True)
    phone = db.Column(db.String(20), nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    # here is the subscription fields
    is_premium = db.Column(db.Boolean, default=False)
    subscription_end = db.Column(db.DateTime, nullable=True)

    def activate_subscription(self, days=30):
        """Activate or extend premium subscription"""
        from datetime import datetime, timedelta
        self.is_premium = True
        if self.subscription_end and self.subscription_end > datetime.utcnow():
            self.subscription_end += timedelta(days=days)
        else:
            self.subscription_end = datetime.utcnow() + timedelta(days=days)

    def check_subscription(self):
        """Check if user still has an active premium subscription"""
        from datetime import datetime
        if self.is_premium and self.subscription_end and self.subscription_end > datetime.utcnow():
            return True
        else:
            self.is_premium = False
            return False
 
    def __repr__(self):
        return f'<User {self.username}>'
from werkzeug.security import generate_password_hash, check_password_hash

def set_password(self, password):
    self.password_hash = generate_password_hash(password)

def check_password(self, password):
    return check_password_hash(self.password_hash, password)



