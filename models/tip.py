from . import db
from datetime import datetime

class Tip(db.Model):
    __tablename__ = 'tips'

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    content = db.Column(db.Text, nullable=False)
    crop = db.Column(db.String(100), nullable=True)
    region_id = db.Column(db.Integer, db.ForeignKey('regions.id'), nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    region = db.relationship('Region', backref=db.backref('tips', lazy=True))

    def __repr__(self):
        return f'<Tip {self.title}>'

