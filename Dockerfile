FROM python:3.12-slim

WORKDIR /app

# for psycopg2
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential libpq-dev curl

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

ENTRYPOINT ["bash", "-c", "alembic upgrade head && python3 main.py"]
