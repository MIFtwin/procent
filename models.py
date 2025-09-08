from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class Partner(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    partner_type = db.Column(db.String(50), nullable=False)
    director = db.Column(db.String(100), nullable=False)
    phone = db.Column(db.String(20), nullable=False)
    rating = db.Column(db.Integer, default=0)
    total_sales = db.Column(db.Float, default=0.0)
    discount = db.Column(db.Integer, default=0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def calculate_discount(self):
        if self.total_sales >= 300000:
            return 15
        elif self.total_sales >= 50000:
            return 10
        elif self.total_sales >= 10000:
            return 5
        else:
            return 0
    
    def update_discount(self):
        self.discount = self.calculate_discount()
        return self.discount