# Flask Event Calendar Application

A proof-of-concept Flask web application demonstrating API handling, calendar functionality, and comprehensive data validation. This application is a **pixel-perfect replica** of the ASP.NET Core Event Calendar application.

## Features

### 🔌 RESTful API
- Full CRUD operations for event management
- Standardized JSON responses with success/error wrapper
- Comprehensive error handling
- Marshmallow validation integration
- Proper HTTP status codes

### 📆 Interactive Calendar
- FullCalendar.js integration
- Multiple views (month, week, day)
- Drag-and-drop event rescheduling
- Color-coded event categories
- Event creation, editing, and deletion
- Real-time updates via API

### ✅ Multi-Layer Validation
- Client-side validation with real-time feedback
- Server-side validation with Marshmallow schemas
- Database constraints via SQLAlchemy
- Custom business rules (date ranges, duration limits)

### 🎨 Modern UI
- Premium design with gradient backgrounds
- Smooth animations and transitions
- Responsive, mobile-first layout
- Glassmorphism effects
- Identical styling to ASP.NET version

## Technology Stack

- **Flask 3.0** - Lightweight web framework
- **SQLAlchemy** - ORM and database management
- **Marshmallow** - Data validation and serialization
- **Flask-RESTful** - RESTful API endpoints
- **Flask-CORS** - Cross-origin resource sharing
- **SQLite** - Lightweight database
- **FullCalendar.js** - Interactive calendar component
- **Bootstrap 5** - UI framework
- **Jinja2** - Template engine

## Getting Started

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/z1000biker/flaskeventcalendarapp.git
   cd flaskeventcalendarapp
   ```

2. Create and activate virtual environment:
   ```bash
   # Windows
   python -m venv venv
   .\venv\Scripts\activate

   # Linux/Mac
   python3 -m venv venv
   source venv/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Run the application:
   ```bash
   python run.py
   ```

5. Open your browser and navigate to:
   - **Application**: http://127.0.0.1:5002
   - **Calendar**: http://127.0.0.1:5002/events
   - **API**: http://127.0.0.1:5002/api/events

## Project Structure

```
flask-event-calendar/
├── app/
│   ├── __init__.py              # Flask app factory
│   ├── models.py                # SQLAlchemy models
│   ├── schemas.py               # Marshmallow schemas
│   ├── routes/
│   │   ├── __init__.py
│   │   ├── main.py              # Web routes
│   │   └── api.py               # RESTful API endpoints
│   ├── templates/
│   │   ├── layout.html          # Base layout
│   │   ├── home/
│   │   │   └── index.html       # Landing page
│   │   └── events/
│   │       ├── index.html       # Calendar view
│   │       ├── create.html      # Create form
│   │       └── edit.html        # Edit form
│   └── static/
│       └── css/
│           └── site.css         # Custom styles
├── config.py                    # Configuration
├── requirements.txt             # Python dependencies
└── run.py                       # Application entry point
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/events` | Get all events (with optional date filtering) |
| GET | `/api/events/<id>` | Get event by ID |
| POST | `/api/events` | Create new event |
| PUT | `/api/events/<id>` | Update event |
| DELETE | `/api/events/<id>` | Delete event |

### Example API Response

```json
{
  "success": true,
  "message": "Retrieved 4 event(s)",
  "data": [
    {
      "id": 1,
      "title": "Project Kickoff Meeting",
      "description": "Initial meeting to discuss project scope",
      "startDate": "2025-11-26T10:00:00",
      "endDate": "2025-11-26T11:00:00",
      "location": "Conference Room A",
      "category": "Meeting",
      "isAllDay": false,
      "color": "#f59e0b"
    }
  ],
  "errors": []
}
```

## Event Categories

Events are color-coded by category:
- **Work** - Blue (#3b82f6)
- **Personal** - Green (#10b981)
- **Meeting** - Orange (#f59e0b)
- **Holiday** - Red (#ef4444)
- **General** - Purple (#6366f1)

## Database

The application uses SQLite for data storage. The database is automatically created on first run with seed data including 4 sample events:

1. Project Kickoff Meeting
2. Code Review Session
3. Team Building Event
4. Christmas Holiday

## Validation Rules

- **Title**: Required, 3-200 characters
- **Description**: Optional, max 1000 characters
- **Start Date**: Required, must be before end date
- **End Date**: Required, must be after start date
- **Category**: Required, must be from predefined list
- **Duration**: Non-all-day events cannot exceed 24 hours
- **All-Day Events**: Must start at midnight

## Development

### Running in Debug Mode

The application runs in debug mode by default when using `python run.py`. For production deployment, use a WSGI server like Gunicorn:

```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5002 run:app
```

### Database Management

The database is automatically created and seeded on first run. To reset the database:

1. Delete the `events.db` file
2. Restart the application

## Comparison with ASP.NET Version

This Flask application is a **pixel-perfect replica** of the ASP.NET Core Event Calendar application:

| Feature | ASP.NET | Flask |
|---------|---------|-------|
| Framework | ASP.NET Core 8.0 | Flask 3.0 |
| ORM | Entity Framework Core | SQLAlchemy |
| Validation | FluentValidation | Marshmallow |
| Templates | Razor | Jinja2 |
| **UI/UX** | ✅ | ✅ Identical |
| **Features** | ✅ | ✅ Identical |
| **API** | ✅ | ✅ Identical |

## License

This is a proof-of-concept application for demonstration purposes.

## Author

Created as a demonstration of Flask capabilities including API development, calendar integration, and data validation - matching the functionality of an ASP.NET Core application.
