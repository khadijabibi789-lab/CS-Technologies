# CS Technologies Rawalpindi — Backend

Django + Django REST Framework backend serving site content and handling form submissions.
SQL database (SQLite for dev — swap to PostgreSQL/MySQL in `config/settings.py` for production).

## Setup

```bash
cd django_backend
python -m venv .venv
.venv\Scripts\activate          # Windows
# source .venv/bin/activate     # macOS/Linux
pip install -r requirements.txt
python manage.py migrate
python manage.py seed           # load default courses/schedule/instructors/etc.
python manage.py createsuperuser
python manage.py runserver
```

API now available at `http://127.0.0.1:8000/api/`.

## Endpoints

| Method | URL                          | Description                     |
|--------|------------------------------|---------------------------------|
| GET    | `/api/health/`               | Health check                    |
| GET    | `/api/courses/`              | Active courses                  |
| GET    | `/api/certifications/`       | Certification vouchers          |
| GET    | `/api/schedule/`             | Weekly timetable                |
| GET    | `/api/instructors/`          | Instructor team                 |
| GET    | `/api/testimonials/`         | Student testimonials            |
| GET    | `/api/gallery/`              | Gallery images                  |
| POST   | `/api/inquiry/`              | Admission inquiry form          |
| POST   | `/api/newsletter/`           | Newsletter subscribe            |

## Admin

Visit `/admin/` to edit all content (courses, fees, schedule, instructors) and review
inquiries/subscribers. Inquiry statuses: New → Contacted → Enrolled → Rejected.

## Frontend wiring

The frontend (`js/main.js`) calls these endpoints automatically when the backend is
running on `http://127.0.0.1:8000`. If the API is unreachable, it falls back to the
hardcoded arrays so the site still works standalone.

To change the API base URL, edit `API_BASE` at the top of `js/main.js`.

## Production notes

- Set `DJANGO_SECRET_KEY`, `DJANGO_DEBUG=False`, `DJANGO_ALLOWED_HOSTS` via env vars.
- Switch `DATABASES` to PostgreSQL/MySQL.
- Add the production frontend origin to `CORS_ALLOWED_ORIGINS`.
- Serve `index.html` and static assets via the same host or configure CORS properly.