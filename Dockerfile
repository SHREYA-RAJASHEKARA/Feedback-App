FROM python:3.9-slim

WORKDIR /app

COPY . .

RUN pip install flask flask_sqlalchemy werkzeug

CMD ["python", "app.py"]