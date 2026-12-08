#!/bin/sh
set -e

# Apply database migrations
alembic upgrade head

# Run the Celery worker in the background (free tier has no separate worker service)
celery -A app.workers.celery_app worker --loglevel=info --pool=solo &

# Start the API on the port provided by the platform (Render sets PORT)
exec uvicorn app.main:app --host 0.0.0.0 --port ${PORT:-8000}
