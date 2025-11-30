# Task Analyzer - Ready Project

## What is included
- A minimal Django project named `Backend`
- An app `tasks` with scoring logic, API endpoints:
  - POST /api/tasks/analyze/
  - GET  /api/tasks/suggest/
- Simple frontend files (frontend/index.html, script.js, styles.css)
- requirements.txt
- Basic unit tests for scoring

## How to run (Windows)
1. Create & activate venv:
   ```
   python -m venv venv
   venv\Scripts\activate
   ```
2. Install requirements:
   ```
   pip install -r requirements.txt
   ```
3. Run migrations:
   ```
   python manage.py migrate
   ```
4. Start server:
   ```
   python manage.py runserver
   ```
5. Open frontend/index.html in your browser or visit the API endpoints:
   - POST http://127.0.0.1:8000/api/tasks/analyze/

## Notes
- settings.py uses DEBUG=True and SQLite (default).
- If you run into `DJANGO_SETTINGS_MODULE` issues, ensure you're running `manage.py` from the project root folder (same folder as manage.py).
