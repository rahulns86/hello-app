# 1. Start from a small official Python image
FROM python:3.12-slim

# 2. Work inside /app in the container
WORKDIR /app

# 3. Install dependencies first (this layer is cached between builds)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 4. Copy the code
COPY app.py .

# 5. Default settings (can be overridden with -e or in Kubernetes)
ENV APP_VERSION=v2

# 6. Document the port the app listens on
EXPOSE 5000

# 7. Run with gunicorn, a production server (removes the Flask "development server" warning)
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "2", "--worker-class", "gthread", "--threads", "4", "app:app"]
