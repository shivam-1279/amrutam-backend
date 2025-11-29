# Amrutam Telemedicine API (minimal)

## Quick start (local, development)
1. Install Python 3.11, Docker (optional)
2. Copy `.env.example` to `.env` and adjust if needed.
3. Run locally with SQLite:
   ```
   cd services/api
   python -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   python manage.py migrate
   python manage.py createsuperuser
   python manage.py runserver
   ```
4. Or use docker-compose:
   ```
   docker-compose up --build
   ```

Endpoints:
- POST /api/auth/register/  - register
- POST /api/auth/token/     - obtain token (basic DRF token)
- GET  /api/doctors/        - list doctors
- GET  /api/doctors/slots/  - list slots
- POST /api/consultations/  - create consultation (requires Idempotency-Key header)
