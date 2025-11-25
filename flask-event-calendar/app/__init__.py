from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
from config import Config

db = SQLAlchemy()

def create_app(config_class=Config):
    """Flask application factory"""
    app = Flask(__name__)
    app.config.from_object(config_class)
    
    # Initialize extensions
    db.init_app(app)
    CORS(app)
    
    # Register blueprints
    from app.routes import main, api
    app.register_blueprint(main.bp)
    app.register_blueprint(api.bp, url_prefix='/api')
    
    # Create database tables
    with app.app_context():
        db.create_all()
        # Seed data if empty
        from app.models import Event
        if Event.query.count() == 0:
            seed_data(db)
    
    return app

def seed_data(db):
    """Seed database with initial events (matching ASP.NET seed data)"""
    from app.models import Event
    from datetime import datetime, timedelta
    
    now = datetime.now()
    
    events = [
        Event(
            title='Project Kickoff Meeting',
            description='Initial meeting to discuss project scope and timeline',
            start_date=now.replace(hour=10, minute=0, second=0, microsecond=0) + timedelta(days=1),
            end_date=now.replace(hour=11, minute=0, second=0, microsecond=0) + timedelta(days=1),
            location='Conference Room A',
            category='Meeting',
            is_all_day=False
        ),
        Event(
            title='Code Review Session',
            description='Review pull requests and discuss code quality improvements',
            start_date=now.replace(hour=14, minute=0, second=0, microsecond=0) + timedelta(days=2),
            end_date=now.replace(hour=15, minute=30, second=0, microsecond=0) + timedelta(days=2),
            location='Virtual - Teams',
            category='Work',
            is_all_day=False
        ),
        Event(
            title='Team Building Event',
            description='Annual team building activities and lunch',
            start_date=(now + timedelta(days=5)).replace(hour=0, minute=0, second=0, microsecond=0),
            end_date=(now + timedelta(days=5)).replace(hour=0, minute=0, second=0, microsecond=0),
            location='City Park',
            category='Personal',
            is_all_day=True
        ),
        Event(
            title='Christmas Holiday',
            description='Office closed for Christmas celebration',
            start_date=datetime(2025, 12, 25, 0, 0, 0),
            end_date=datetime(2025, 12, 25, 0, 0, 0),
            location='N/A',
            category='Holiday',
            is_all_day=True
        )
    ]
    
    for event in events:
        db.session.add(event)
    
    db.session.commit()
