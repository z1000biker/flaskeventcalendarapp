from datetime import datetime
from app import db

class Event(db.Model):
    """Event model matching ASP.NET Event entity"""
    __tablename__ = 'events'
    
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.String(1000))
    start_date = db.Column(db.DateTime, nullable=False, index=True)
    end_date = db.Column(db.DateTime, nullable=False)
    location = db.Column(db.String(300))
    category = db.Column(db.String(50), nullable=False, index=True)
    is_all_day = db.Column(db.Boolean, default=False)
    
    @property
    def color(self):
        """Return color based on category (matching ASP.NET)"""
        colors = {
            'Work': '#3b82f6',
            'Personal': '#10b981',
            'Meeting': '#f59e0b',
            'Holiday': '#ef4444',
            'General': '#6366f1'
        }
        return colors.get(self.category, '#6366f1')
    
    def to_dict(self):
        """Convert to dictionary for JSON serialization"""
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'startDate': self.start_date.isoformat() if self.start_date else None,
            'endDate': self.end_date.isoformat() if self.end_date else None,
            'location': self.location,
            'category': self.category,
            'isAllDay': self.is_all_day,
            'color': self.color
        }
    
    def __repr__(self):
        return f'<Event {self.title}>'
