from . import db
from datetime import datetime

class PriceReport(db.Model):
    __tablename__ = 'price_reports'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)
    commodity_id = db.Column(db.Integer, db.ForeignKey('commodities.id'), nullable=False)
    region_id = db.Column(db.Integer, db.ForeignKey('regions.id'), nullable=False)

    price = db.Column(db.Float, nullable=False)
    unit = db.Column(db.String(50), nullable=False, default='kg')
    market_name = db.Column(db.String(120), nullable=True)
    reported_at = db.Column(db.DateTime, default=datetime.utcnow)

    user = db.relationship('User', backref=db.backref('price_reports', lazy=True))
    commodity = db.relationship('Commodity', backref=db.backref('price_reports', lazy=True))
    region = db.relationship('Region', backref=db.backref('price_reports', lazy=True))

    def __repr__(self):
        return f'<PriceReport {self.price} {self.unit}>'

