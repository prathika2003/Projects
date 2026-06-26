from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from datetime import datetime

db = SQLAlchemy()

class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    password_hash = db.Column(db.String(200), nullable=False)
    datasets = db.relationship('Dataset', backref='owner', lazy=True)

class Dataset(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    file_name = db.Column(db.String(200), nullable=False)
    upload_date = db.Column(db.DateTime, default=datetime.utcnow)
    industry = db.Column(db.String(100))
    total_revenue = db.Column(db.Float)
    growth_rate = db.Column(db.Float)
    avg_order_value = db.Column(db.Float)
    total_orders = db.Column(db.Integer)
    top_product = db.Column(db.String(200))
    processed_data_json = db.Column(db.Text) # Store key stats as JSON
    reports = db.relationship('AIReport', backref='dataset', lazy=True)

class AIReport(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    dataset_id = db.Column(db.Integer, db.ForeignKey('dataset.id'), nullable=False)
    generated_insights = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
