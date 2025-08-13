# Simple Todo List - Flask + HTMX + Tailwind

A production-ready todo list built with Flask, HTMX, Tailwind CSS, SQLAlchemy 2, and Docker.

## Features

- ✅ Add new todos
- ✅ Mark todos as complete/incomplete
- ✅ Edit todos inline (click on text)
- ✅ Delete todos
- ✅ Responsive design
- ✅ Real-time updates without page refresh
- ✅ SQLite database with SQLAlchemy 2
- ✅ Database migrations with Alembic
- ✅ Docker containerization

## Quick Start with Docker

1. Build and run with Docker Compose:
\`\`\`bash
docker-compose up --build
\`\`\`

2. Open your browser to `http://localhost:5000`

## Manual Setup

1. Install Python dependencies:
\`\`\`bash
pip install -r requirements.txt
\`\`\`

2. Initialize the database:
\`\`\`bash
python init_db.py
\`\`\`

3. Run database migrations (optional):
\`\`\`bash
alembic upgrade head
\`\`\`

4. Run the application:
\`\`\`bash
python app.py
\`\`\`

5. Open your browser to `http://localhost:5000`

## Database Management

### Initialize Database
\`\`\`bash
python init_db.py
\`\`\`

### Create New Migration
\`\`\`bash
alembic revision --autogenerate -m "Description of changes"
\`\`\`

### Apply Migrations
\`\`\`bash
alembic upgrade head
\`\`\`

### Rollback Migration
\`\`\`bash
alembic downgrade -1
\`\`\`

## Docker Commands

### Build and Run
\`\`\`bash
docker-compose up --build
\`\`\`

### Run in Background
\`\`\`bash
docker-compose up -d
\`\`\`

### Stop Services
\`\`\`bash
docker-compose down
\`\`\`

### View Logs
\`\`\`bash
docker-compose logs -f
\`\`\`

## Project Structure

\`\`\`
├── app.py                 # Main Flask application
├── models.py              # SQLAlchemy models
├── config.py              # Configuration settings
├── init_db.py             # Database initialization script
├── requirements.txt       # Python dependencies
├── Dockerfile             # Docker configuration
├── docker-compose.yml     # Docker Compose configuration
├── alembic.ini            # Alembic configuration
├── migrations/            # Database migration files
│   ├── env.py
│   ├── script.py.mako
│   └── versions/
└── templates/             # HTML templates
    ├── base.html
    ├── index.html
    └── todo_item.html
\`\`\`

## Technology Stack

- **Flask** - Python web framework
- **HTMX** - Dynamic interactions without JavaScript
- **Tailwind CSS** - Utility-first CSS framework
- **SQLAlchemy 2** - Modern Python SQL toolkit and ORM
- **Alembic** - Database migration tool
- **SQLite** - Lightweight database (easily replaceable with PostgreSQL)
- **Docker** - Containerization platform

## HTMX Features Used

- `hx-post` - Submit forms via AJAX
- `hx-delete` - Delete items via AJAX  
- `hx-target` - Specify where to place response
- `hx-swap` - Control how content is swapped
- `hx-confirm` - Show confirmation dialogs

## Environment Variables

- `DATABASE_URL` - Database connection string (default: SQLite)
- `SECRET_KEY` - Flask secret key for sessions
- `FLASK_ENV` - Flask environment (development/production)
