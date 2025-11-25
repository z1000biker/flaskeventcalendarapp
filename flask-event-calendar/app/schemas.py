from marshmallow import Schema, fields, validates, ValidationError, validates_schema
from datetime import datetime

class EventSchema(Schema):
    """Event validation schema matching ASP.NET FluentValidation"""
    id = fields.Int(dump_only=True)
    title = fields.Str(required=True, error_messages={'required': 'Title is required'})
    description = fields.Str(allow_none=True)
    start_date = fields.DateTime(required=True, error_messages={'required': 'Start date is required'})
    end_date = fields.DateTime(required=True, error_messages={'required': 'End date is required'})
    location = fields.Str(allow_none=True)
    category = fields.Str(required=True, error_messages={'required': 'Category is required'})
    is_all_day = fields.Bool(missing=False)
    color = fields.Str(dump_only=True)
    
    @validates('title')
    def validate_title(self, value):
        """Validate title length (matching ASP.NET)"""
        if not value or len(value.strip()) < 3:
            raise ValidationError('Title must be at least 3 characters')
        if len(value) > 200:
            raise ValidationError('Title cannot exceed 200 characters')
    
    @validates('description')
    def validate_description(self, value):
        """Validate description length"""
        if value and len(value) > 1000:
            raise ValidationError('Description cannot exceed 1000 characters')
    
    @validates('location')
    def validate_location(self, value):
        """Validate location length"""
        if value and len(value) > 300:
            raise ValidationError('Location cannot exceed 300 characters')
    
    @validates('category')
    def validate_category(self, value):
        """Validate category is from allowed list"""
        valid_categories = ['Work', 'Personal', 'Meeting', 'Holiday', 'General']
        if value not in valid_categories:
            raise ValidationError(f'Category must be one of: {", ".join(valid_categories)}')
    
    @validates_schema
    def validate_dates(self, data, **kwargs):
        """Validate date range (matching ASP.NET FluentValidation)"""
        if 'start_date' in data and 'end_date' in data:
            if data['start_date'] >= data['end_date']:
                raise ValidationError('Start date must be before end date', 'start_date')
            
            # Non-all-day events cannot exceed 24 hours
            if not data.get('is_all_day', False):
                duration = (data['end_date'] - data['start_date']).total_seconds() / 3600
                if duration > 24:
                    raise ValidationError('Non-all-day events cannot exceed 24 hours duration')
