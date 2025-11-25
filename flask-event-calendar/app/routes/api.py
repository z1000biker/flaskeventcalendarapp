from flask import Blueprint, jsonify, request
from app import db
from app.models import Event
from app.schemas import EventSchema
from marshmallow import ValidationError
from datetime import datetime

bp = Blueprint('api', __name__)
event_schema = EventSchema()
events_schema = EventSchema(many=True)

def api_response(success=True, message='', data=None, errors=None):
    """Standardized API response matching ASP.NET ApiResponse<T>"""
    return jsonify({
        'success': success,
        'message': message,
        'data': data,
        'errors': errors or []
    })

@bp.route('/events', methods=['GET'])
def get_events():
    """Get all events with optional date range filtering"""
    try:
        start = request.args.get('start')
        end = request.args.get('end')
        
        query = Event.query
        
        if start:
            start_date = datetime.fromisoformat(start.replace('Z', '+00:00'))
            query = query.filter(Event.end_date >= start_date)
        
        if end:
            end_date = datetime.fromisoformat(end.replace('Z', '+00:00'))
            query = query.filter(Event.start_date <= end_date)
        
        events = query.order_by(Event.start_date).all()
        events_data = [event.to_dict() for event in events]
        
        return api_response(
            success=True,
            message=f'Retrieved {len(events_data)} event(s)',
            data=events_data
        )
    except Exception as e:
        return api_response(
            success=False,
            message='An error occurred while retrieving events',
            errors=[str(e)]
        ), 500

@bp.route('/events/<int:id>', methods=['GET'])
def get_event(id):
    """Get a single event by ID"""
    try:
        event = Event.query.get(id)
        
        if not event:
            return api_response(
                success=False,
                message=f'Event with ID {id} not found'
            ), 404
        
        return api_response(
            success=True,
            data=event.to_dict()
        )
    except Exception as e:
        return api_response(
            success=False,
            message='An error occurred while retrieving the event',
            errors=[str(e)]
        ), 500

@bp.route('/events', methods=['POST'])
def create_event():
    """Create a new event"""
    try:
        # Validate request data
        event_data = event_schema.load(request.json)
        
        # Create new event
        event = Event(
            title=event_data['title'],
            description=event_data.get('description'),
            start_date=event_data['start_date'],
            end_date=event_data['end_date'],
            location=event_data.get('location'),
            category=event_data['category'],
            is_all_day=event_data.get('is_all_day', False)
        )
        
        db.session.add(event)
        db.session.commit()
        
        return api_response(
            success=True,
            message='Event created successfully',
            data=event.to_dict()
        ), 201
        
    except ValidationError as e:
        return api_response(
            success=False,
            message='Validation failed',
            errors=[f"{field}: {', '.join(messages)}" for field, messages in e.messages.items()]
        ), 400
    except Exception as e:
        return api_response(
            success=False,
            message='An error occurred while creating the event',
            errors=[str(e)]
        ), 500

@bp.route('/events/<int:id>', methods=['PUT'])
def update_event(id):
    """Update an existing event"""
    try:
        event = Event.query.get(id)
        
        if not event:
            return api_response(
                success=False,
                message=f'Event with ID {id} not found'
            ), 404
        
        # Validate request data
        event_data = event_schema.load(request.json)
        
        # Update event
        event.title = event_data['title']
        event.description = event_data.get('description')
        event.start_date = event_data['start_date']
        event.end_date = event_data['end_date']
        event.location = event_data.get('location')
        event.category = event_data['category']
        event.is_all_day = event_data.get('is_all_day', False)
        
        db.session.commit()
        
        return api_response(
            success=True,
            message='Event updated successfully',
            data=event.to_dict()
        )
        
    except ValidationError as e:
        return api_response(
            success=False,
            message='Validation failed',
            errors=[f"{field}: {', '.join(messages)}" for field, messages in e.messages.items()]
        ), 400
    except Exception as e:
        return api_response(
            success=False,
            message='An error occurred while updating the event',
            errors=[str(e)]
        ), 500

@bp.route('/events/<int:id>', methods=['DELETE'])
def delete_event(id):
    """Delete an event"""
    try:
        event = Event.query.get(id)
        
        if not event:
            return api_response(
                success=False,
                message=f'Event with ID {id} not found'
            ), 404
        
        db.session.delete(event)
        db.session.commit()
        
        return api_response(
            success=True,
            message='Event deleted successfully',
            data={'id': id}
        )
        
    except Exception as e:
        return api_response(
            success=False,
            message='An error occurred while deleting the event',
            errors=[str(e)]
        ), 500
