FROM python:3.11-slim

#adds a non-root user
RUN adduser --disabled-password appuser

WORKDIR /carhub

#copies the requirements.txt file
COPY requirements.txt requirements.txt

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

RUN chown -R appuser /carhub

USER appuser

#exposes port
EXPOSE 5000

CMD ["gunicorn", "-w", "3", "-b", "0.0.0.0:5000", "app:app"]

FROM python:3.10-slim

WORKDIR /app

COPY . /app

RUN pip install --no-cache-dir -r requirements.txt

EXPOSE 5000

ENV FLASK_APP=app.py
ENV FLASK_ENV=production
ENV SECRET_KEY="super-secure-key"

CMD ["python", "app.py"]
