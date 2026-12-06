#!/bin/sh
set -e
python -m alembic upgrade head
python seed.py || echo "Seeding failed, continuing without it"
exec uvicorn main:app --host 0.0.0.0 --port 8000