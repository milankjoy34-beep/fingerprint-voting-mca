# BioVote Pro — MCA-Level Fingerprint Voting Prototype

A polished academic prototype using **React + Flask + PostgreSQL**, with a virtual fingerprint adapter and a production-style backend structure.

## What is improved
- Flask application factory + Blueprints
- PostgreSQL + SQLAlchemy
- Alembic/Flask-Migrate initial migration included
- JWT access + refresh token flow
- Automatic frontend token refresh
- Argon2 password hashing
- Audit logs and request IDs
- Transaction-safe vote casting with row locking
- Database uniqueness constraints and indexes
- Docker Compose + Gunicorn
- Health check and API endpoint documentation
- Clean virtual fingerprint adapter for later hardware integration

## Run locally

1. Copy `.env.example` to `.env`.
2. Create PostgreSQL database `fingerprint_voting`.
3. Run:

```bash
cd backend
python -m venv .venv
# activate the environment
pip install -r requirements.txt
flask --app run.py db upgrade
python seed.py
flask --app run.py run --debug
```

Frontend:

```bash
cd frontend
npm install
npm run dev
```

Open the Vite URL shown in the terminal.

## Docker

```bash
docker compose up --build
```

## Demo credentials
- Admin: `admin`
- Password: `admin123`
- Virtual fingerprint IDs: `1001`, `1002`, `1003`, `1004`

## Important
This is an MCA/demo system, not a real public-election platform. The fingerprint scanner is virtual and does not perform biometric matching. For a real biometric deployment, use a certified sensor, secure template handling, encryption/key management, privacy controls, independent security review, and applicable election/privacy requirements.
