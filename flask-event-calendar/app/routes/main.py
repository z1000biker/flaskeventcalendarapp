from flask import Blueprint, render_template, request, redirect, url_for, flash
from app import db
from app.models import Event
from app.schemas import EventSchema
from marshmallow import ValidationError
from datetime import datetime

bp = Blueprint('main', __name__)
event_schema = EventSchema()

@bp.route('/')
def index():
    """Home page"""
    return render_template('home/index.html')

@bp.route('/events')
def events_index():
    """Calendar view"""
    events = Event.query.order_by(Event.start_date).all()
    return render_template('events/index.html', events=events)

@bp.route('/events/create', methods=['GET', 'POST'])
def create_event():
    """Create event form"""
    if request.method == 'POST':
        try:
            # Prepare data from form
            event_data = {
                'title': request.form.get('title'),
                'description': request.form.get('description'),
                'start_date': datetime.fromisoformat(request.form.get('start_date')),
                'end_date': datetime.fromisoformat(request.form.get('end_date')),
                'location': request.form.get('location'),
                'category': request.form.get('category'),
                'is_all_day': request.form.get('is_all_day') == 'on'
            }
            
            # Validate
            validated_data = event_schema.load(event_data)
            
            # Create event
            event = Event(
                title=validated_data['title'],
                description=validated_data.get('description'),
                start_date=validated_data['start_date'],
                end_date=validated_data['end_date'],
                location=validated_data.get('location'),
                category=validated_data['category'],
                is_all_day=validated_data.get('is_all_day', False)
            )
            
            db.session.add(event)
            db.session.commit()
            
            flash('Event created successfully!', 'success')
            return redirect(url_for('main.events_index'))
            
        except ValidationError as e:
            for field, messages in e.messages.items():
                for message in messages:
                    flash(f'{field}: {message}', 'danger')
        except Exception as e:
            flash(f'An error occurred: {str(e)}', 'danger')
    
    # Get query parameters for pre-filling dates
    start = request.args.get('start')
    end = request.args.get('end')
    
    return render_template('events/create.html', start=start, end=end)

@bp.route('/events/edit/<int:id>', methods=['GET', 'POST'])
def edit_event(id):
    """Edit event form"""
    event = Event.query.get_or_404(id)
    
    if request.method == 'POST':
        try:
            # Prepare data from form
            event_data = {
                'title': request.form.get('title'),
                'description': request.form.get('description'),
                'start_date': datetime.fromisoformat(request.form.get('start_date')),
                'end_date': datetime.fromisoformat(request.form.get('end_date')),
                'location': request.form.get('location'),
                'category': request.form.get('category'),
                'is_all_day': request.form.get('is_all_day') == 'on'
            }
            
            # Validate
            validated_data = event_schema.load(event_data)
            
            # Update event
            event.title = validated_data['title']
            event.description = validated_data.get('description')
            event.start_date = validated_data['start_date']
            event.end_date = validated_data['end_date']
            event.location = validated_data.get('location')
            event.category = validated_data['category']
            event.is_all_day = validated_data.get('is_all_day', False)
            
            db.session.commit()
            
            flash('Event updated successfully!', 'success')
            return redirect(url_for('main.events_index'))
            
        except ValidationError as e:
            for field, messages in e.messages.items():
                for message in messages:
                    flash(f'{field}: {message}', 'danger')
        except Exception as e:
            flash(f'An error occurred: {str(e)}', 'danger')
    
    return render_template('events/edit.html', event=event)

@bp.route('/events/delete/<int:id>', methods=['POST'])
def delete_event(id):
    """Delete event"""
    try:
        event = Event.query.get_or_404(id)
        db.session.delete(event)
        db.session.commit()
        flash('Event deleted successfully!', 'success')
    except Exception as e:
        flash(f'An error occurred: {str(e)}', 'danger')
    
    return redirect(url_for('main.events_index'))
