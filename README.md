# Flask Event Calendar Application

<div align="center">

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Flask](https://img.shields.io/badge/Flask-3.0-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)
![Status](https://img.shields.io/badge/Status-Production%20Ready-brightgreen.svg)

A modern, full-featured event calendar web application built with Flask. This is a **pixel-perfect replica** of the [ASP.NET Core Event Calendar](https://github.com/z1000biker/aspneteventcalendarapp), demonstrating identical functionality with Python/Flask.

[Features](#features) • [Demo](#demo) • [Installation](#installation) • [API Documentation](#api-documentation) • [Contributing](#contributing)

</div>

---

## 📸 Screenshots

<div align="center">

### Home Page
![Home Page](https://raw.githubusercontent.com/z1000biker/flaskeventcalendarapp/main/docs/screenshots/home.png)

### Interactive Calendar
![Calendar View](https://raw.githubusercontent.com/z1000biker/flaskeventcalendarapp/main/docs/screenshots/calendar.png)

### Event Management
![Create Event](https://raw.githubusercontent.com/z1000biker/flaskeventcalendarapp/main/docs/screenshots/create.png)

</div>

---

## ✨ Features

### 🔌 RESTful API
- ✅ Full CRUD operations for event management
- ✅ Standardized JSON responses with success/error wrapper
- ✅ Comprehensive error handling and logging
- ✅ Marshmallow validation integration
- ✅ Proper HTTP status codes (200, 201, 400, 404, 500)
- ✅ CORS support for cross-origin requests

### 📆 Interactive Calendar
- ✅ FullCalendar.js integration with beautiful UI
- ✅ Multiple views: Month, Week, Day
- ✅ Drag-and-drop event rescheduling
- ✅ Event resizing with mouse
- ✅ Color-coded event categories
- ✅ Click to create new events
- ✅ Event details modal with edit/delete actions
- ✅ Real-time updates via API

### ✅ Multi-Layer Validation
- ✅ **Client-side**: Real-time validation with JavaScript
- ✅ **Server-side**: Marshmallow schemas with custom validators
- ✅ **Database**: SQLAlchemy constraints and indexes
- ✅ Custom business rules (date ranges, duration limits)
- ✅ User-friendly error messages

### 🎨 Modern UI/UX
- ✅ Premium design with gradient backgrounds
- ✅ Smooth animations and transitions
- ✅ Glassmorphism effects
- ✅ Responsive, mobile-first layout
- ✅ Bootstrap 5 integration
- ✅ Accessible and intuitive interface

---

## 🚀 Demo

**Live Demo**: [Coming Soon]

**Local Demo**:
```bash
git clone https://github.com/z1000biker/flaskeventcalendarapp.git
cd flaskeventcalendarapp
python -m venv venv
source venv/bin/activate  # On Windows: .\venv\Scripts\activate
pip install -r requirements.txt
python run.py
```
Then open http://127.0.0.1:5002 in your browser.

---

## 🛠️ Technology Stack

| Category | Technology |
|----------|-----------|
| **Backend** | Flask 3.0, Python 3.8+ |
| **Database** | SQLAlchemy ORM, SQLite |
| **Validation** | Marshmallow 3.20+ |
| **API** | Flask-RESTful, Flask-CORS |
| **Frontend** | FullCalendar.js 6.1, Bootstrap 5 |
| **Templates** | Jinja2 |
| **Styling** | Custom CSS with animations |

---

## 📋 Prerequisites

- **Python**: 3.8 or higher
- **pip**: Python package manager
- **Git**: For cloning the repository
- **Modern Browser**: Chrome, Firefox, Safari, or Edge

---

## 📥 Installation

### Quick Start

```bash
# 1. Clone the repository
git clone https://github.com/z1000biker/flaskeventcalendarapp.git
cd flaskeventcalendarapp

# 2. Create virtual environment
python -m venv venv

# 3. Activate virtual environment
# Windows:
.\venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# 4. Install dependencies
pip install -r requirements.txt

# 5. Run the application
python run.py
```

### Detailed Setup

#### Windows
```powershell
# Clone repository
git clone https://github.com/z1000biker/flaskeventcalendarapp.git
cd flaskeventcalendarapp

# Create and activate virtual environment
python -m venv venv
.\venv\Scripts\activate

# Upgrade pip
python -m pip install --upgrade pip

# Install dependencies
pip install -r requirements.txt

# Run application
python run.py
```

#### Linux/Mac
```bash
# Clone repository
git clone https://github.com/z1000biker/flaskeventcalendarapp.git
cd flaskeventcalendarapp

# Create and activate virtual environment
python3 -m venv venv
source venv/bin/activate

# Upgrade pip
pip install --upgrade pip

# Install dependencies
pip install -r requirements.txt

# Run application
python run.py
```

### Access the Application

Once running, open your browser and navigate to:

- **Home Page**: http://127.0.0.1:5002
- **Calendar**: http://127.0.0.1:5002/events
- **API Endpoint**: http://127.0.0.1:5002/api/events

---

## 📁 Project Structure

```
flaskeventcalendarapp/
├── app/
│   ├── __init__.py              # Flask app factory with DB initialization
│   ├── models.py                # SQLAlchemy Event model
│   ├── schemas.py               # Marshmallow validation schemas
│   ├── routes/
│   │   ├── __init__.py          # Routes package
│   │   ├── main.py              # Web routes (MVC-style)
│   │   └── api.py               # RESTful API endpoints
│   ├── templates/
│   │   ├── layout.html          # Base template with navigation
│   │   ├── home/
│   │   │   └── index.html       # Landing page
│   │   └── events/
│   │       ├── index.html       # Calendar view
│   │       ├── create.html      # Create event form
│   │       └── edit.html        # Edit event form
│   └── static/
│       └── css/
│           └── site.css         # Custom styles with animations
├── config.py                    # Application configuration
├── requirements.txt             # Python dependencies
├── run.py                       # Application entry point
├── .gitignore                   # Git ignore rules
└── README.md                    # This file
```

---

## 🔌 API Documentation

### Base URL
```
http://127.0.0.1:5002/api
```

### Endpoints

#### Get All Events
```http
GET /api/events
```

**Query Parameters:**
- `start` (optional): ISO 8601 date string - Filter events starting after this date
- `end` (optional): ISO 8601 date string - Filter events ending before this date

**Response:**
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

#### Get Single Event
```http
GET /api/events/{id}
```

**Response:**
```json
{
  "success": true,
  "message": "",
  "data": {
    "id": 1,
    "title": "Project Kickoff Meeting",
    "description": "Initial meeting to discuss project scope",
    "startDate": "2025-11-26T10:00:00",
    "endDate": "2025-11-26T11:00:00",
    "location": "Conference Room A",
    "category": "Meeting",
    "isAllDay": false,
    "color": "#f59e0b"
  },
  "errors": []
}
```

#### Create Event
```http
POST /api/events
Content-Type: application/json
```

**Request Body:**
```json
{
  "title": "Team Meeting",
  "description": "Weekly sync",
  "start_date": "2025-11-27T14:00:00",
  "end_date": "2025-11-27T15:00:00",
  "location": "Room 101",
  "category": "Meeting",
  "is_all_day": false
}
```

**Response:** (201 Created)
```json
{
  "success": true,
  "message": "Event created successfully",
  "data": {
    "id": 5,
    "title": "Team Meeting",
    ...
  },
  "errors": []
}
```

#### Update Event
```http
PUT /api/events/{id}
Content-Type: application/json
```

**Request Body:** Same as Create Event

**Response:** (200 OK)
```json
{
  "success": true,
  "message": "Event updated successfully",
  "data": { ... },
  "errors": []
}
```

#### Delete Event
```http
DELETE /api/events/{id}
```

**Response:** (200 OK)
```json
{
  "success": true,
  "message": "Event deleted successfully",
  "data": {
    "id": 5
  },
  "errors": []
}
```

### Error Responses

**Validation Error (400):**
```json
{
  "success": false,
  "message": "Validation failed",
  "data": null,
  "errors": [
    "title: Title must be at least 3 characters",
    "start_date: Start date must be before end date"
  ]
}
```

**Not Found (404):**
```json
{
  "success": false,
  "message": "Event with ID 999 not found",
  "data": null,
  "errors": []
}
```

**Server Error (500):**
```json
{
  "success": false,
  "message": "An error occurred while processing your request",
  "data": null,
  "errors": ["Internal server error details"]
}
```

---

## 🎨 Event Categories

Events are automatically color-coded based on their category:

| Category | Color | Hex Code |
|----------|-------|----------|
| **Work** | 🔵 Blue | `#3b82f6` |
| **Personal** | 🟢 Green | `#10b981` |
| **Meeting** | 🟠 Orange | `#f59e0b` |
| **Holiday** | 🔴 Red | `#ef4444` |
| **General** | 🟣 Purple | `#6366f1` |

---

## 🗄️ Database

### Schema

The application uses SQLite with the following schema:

**Events Table:**
```sql
CREATE TABLE events (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title VARCHAR(200) NOT NULL,
    description VARCHAR(1000),
    start_date DATETIME NOT NULL,
    end_date DATETIME NOT NULL,
    location VARCHAR(300),
    category VARCHAR(50) NOT NULL,
    is_all_day BOOLEAN DEFAULT 0
);

CREATE INDEX ix_events_start_date ON events (start_date);
CREATE INDEX ix_events_category ON events (category);
```

### Seed Data

The database is automatically populated with 4 sample events on first run:

1. **Project Kickoff Meeting** - Tomorrow, 10:00-11:00 AM
2. **Code Review Session** - Day after tomorrow, 2:00-3:30 PM
3. **Team Building Event** - 5 days from now, All day
4. **Christmas Holiday** - December 25, 2025, All day

### Database Management

**Reset Database:**
```bash
# Stop the application
# Delete the database file
rm events.db  # Linux/Mac
del events.db  # Windows
# Restart the application - it will recreate with seed data
python run.py
```

**Backup Database:**
```bash
cp events.db events_backup.db  # Linux/Mac
copy events.db events_backup.db  # Windows
```

---

## ✅ Validation Rules

### Title
- ✅ **Required**
- ✅ Minimum length: 3 characters
- ✅ Maximum length: 200 characters

### Description
- ✅ Optional
- ✅ Maximum length: 1000 characters

### Dates
- ✅ **Start Date**: Required
- ✅ **End Date**: Required
- ✅ End date must be after start date
- ✅ Non-all-day events cannot exceed 24 hours duration

### Location
- ✅ Optional
- ✅ Maximum length: 300 characters

### Category
- ✅ **Required**
- ✅ Must be one of: Work, Personal, Meeting, Holiday, General

### All-Day Events
- ✅ Optional boolean flag
- ✅ When true, time portion is ignored

---

## 🚀 Deployment

### Production Deployment with Gunicorn

```bash
# Install Gunicorn
pip install gunicorn

# Run with 4 worker processes
gunicorn -w 4 -b 0.0.0.0:5002 run:app

# With logging
gunicorn -w 4 -b 0.0.0.0:5002 --access-logfile - --error-logfile - run:app
```

### Docker Deployment

```dockerfile
# Dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 5002

CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:5002", "run:app"]
```

```bash
# Build and run
docker build -t flask-event-calendar .
docker run -p 5002:5002 flask-event-calendar
```

### Environment Variables

```bash
# .env file
SECRET_KEY=your-secret-key-here
FLASK_ENV=production
DATABASE_URL=sqlite:///events.db
```

---

## 🔧 Development

### Running in Debug Mode

```bash
# Debug mode is enabled by default in run.py
python run.py
```

### Running Tests

```bash
# Install test dependencies
pip install pytest pytest-cov

# Run tests
pytest

# Run with coverage
pytest --cov=app tests/
```

### Code Quality

```bash
# Install development tools
pip install black flake8 pylint

# Format code
black .

# Lint code
flake8 app/
pylint app/
```

---

## 🐛 Troubleshooting

### Common Issues

**Issue: Port 5002 already in use**
```bash
# Solution: Change port in run.py
# Edit run.py and change: app.run(debug=True, port=5003)
```

**Issue: Database locked error**
```bash
# Solution: Close all connections and restart
# Make sure only one instance is running
```

**Issue: Module not found errors**
```bash
# Solution: Ensure virtual environment is activated
source venv/bin/activate  # Linux/Mac
.\venv\Scripts\activate   # Windows

# Reinstall dependencies
pip install -r requirements.txt
```

**Issue: Calendar not displaying**
```bash
# Solution: Check browser console for JavaScript errors
# Ensure FullCalendar CDN is accessible
# Clear browser cache
```

**Issue: Validation errors not showing**
```bash
# Solution: Check Marshmallow schema definitions
# Verify form field names match schema fields
```

### Debug Mode

Enable detailed error messages:
```python
# In run.py
app.run(debug=True, port=5002)
```

### Logging

```python
# Add to config.py for detailed logging
import logging
logging.basicConfig(level=logging.DEBUG)
```

---

## 🤝 Contributing

Contributions are welcome! Please follow these guidelines:

### How to Contribute

1. **Fork the repository**
   ```bash
   # Click the Fork button on GitHub
   ```

2. **Clone your fork**
   ```bash
   git clone https://github.com/YOUR_USERNAME/flaskeventcalendarapp.git
   cd flaskeventcalendarapp
   ```

3. **Create a feature branch**
   ```bash
   git checkout -b feature/amazing-feature
   ```

4. **Make your changes**
   - Write clean, documented code
   - Follow PEP 8 style guidelines
   - Add tests for new features

5. **Commit your changes**
   ```bash
   git add .
   git commit -m "Add amazing feature"
   ```

6. **Push to your fork**
   ```bash
   git push origin feature/amazing-feature
   ```

7. **Open a Pull Request**
   - Go to the original repository
   - Click "New Pull Request"
   - Describe your changes

### Code Style

- Follow PEP 8 guidelines
- Use meaningful variable names
- Add docstrings to functions and classes
- Keep functions small and focused
- Write unit tests for new features

### Commit Messages

Use clear, descriptive commit messages:
```
feat: Add event recurrence feature
fix: Resolve calendar timezone issue
docs: Update API documentation
style: Format code with Black
test: Add tests for event validation
```

---

## 📊 Comparison with ASP.NET Version

This Flask application is a **pixel-perfect replica** of the [ASP.NET Core Event Calendar](https://github.com/z1000biker/aspneteventcalendarapp):

| Feature | ASP.NET Core | Flask | Status |
|---------|--------------|-------|--------|
| **Framework** | ASP.NET Core 8.0 | Flask 3.0 | ✅ |
| **Language** | C# | Python | ✅ |
| **ORM** | Entity Framework Core | SQLAlchemy | ✅ |
| **Validation** | FluentValidation | Marshmallow | ✅ |
| **Templates** | Razor (.cshtml) | Jinja2 (.html) | ✅ |
| **API** | Web API Controllers | Flask-RESTful | ✅ |
| **Database** | SQLite | SQLite | ✅ |
| **Frontend** | FullCalendar.js | FullCalendar.js | ✅ |
| **CSS** | Custom | **Identical** (copied) | ✅ |
| **UI/UX** | Modern, Premium | **Identical** | ✅ |
| **Features** | Full CRUD + Calendar | **Identical** | ✅ |
| **Validation** | Multi-layer | **Identical** | ✅ |

### Key Similarities

- ✅ **Identical Visual Appearance**: Same CSS, layout, colors, animations
- ✅ **Identical Functionality**: Same features, same user experience
- ✅ **Identical API**: Same endpoints, same response format
- ✅ **Identical Validation**: Same rules, same error messages
- ✅ **Identical Database**: Same schema, same seed data

### Technology Translation

| ASP.NET Concept | Flask Equivalent |
|-----------------|------------------|
| Controllers | Blueprints + Routes |
| Razor Views | Jinja2 Templates |
| Entity Framework | SQLAlchemy |
| FluentValidation | Marshmallow |
| Dependency Injection | Flask Extensions |
| Middleware | Flask Hooks |

---

## 📝 License

This project is licensed under the MIT License - see below for details:

```
MIT License

Copyright (c) 2025

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

---

## 👨‍💻 Author

**Nik (z1000biker)**

- GitHub: [@z1000biker](https://github.com/z1000biker)
- Project: Demonstration of Flask capabilities matching ASP.NET Core functionality

---

## 🙏 Acknowledgments

- **FullCalendar.js** - Excellent calendar library
- **Bootstrap** - Responsive UI framework
- **Flask Community** - Amazing framework and ecosystem
- **SQLAlchemy** - Powerful ORM
- **Marshmallow** - Elegant validation library

---

## 📚 Resources

### Documentation
- [Flask Documentation](https://flask.palletsprojects.com/)
- [SQLAlchemy Documentation](https://docs.sqlalchemy.org/)
- [Marshmallow Documentation](https://marshmallow.readthedocs.io/)
- [FullCalendar Documentation](https://fullcalendar.io/docs)

### Related Projects
- [ASP.NET Version](https://github.com/z1000biker/aspneteventcalendarapp) - The original C# implementation

---

## 📞 Support

If you encounter any issues or have questions:

1. **Check the [Troubleshooting](#troubleshooting) section**
2. **Search [existing issues](https://github.com/z1000biker/flaskeventcalendarapp/issues)**
3. **Open a [new issue](https://github.com/z1000biker/flaskeventcalendarapp/issues/new)** with:
   - Detailed description
   - Steps to reproduce
   - Expected vs actual behavior
   - Screenshots if applicable
   - Environment details (OS, Python version)

---

## ⭐ Star History

If you find this project useful, please consider giving it a star! ⭐

---

<div align="center">

**Built with ❤️ using Flask and Python**

[⬆ Back to Top](#flask-event-calendar-application)

</div>
