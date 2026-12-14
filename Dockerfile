FROM python:3.12-slim

WORKDIR /app
ENV DJANGO_DEBUG=0

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .
RUN python manage.py collectstatic --noinput

RUN useradd app && chown -R app /app
USER app

EXPOSE 8080
CMD python manage.py migrate --noinput && gunicorn chessboard.wsgi:application --bind 0.0.0.0:${PORT:-8080}
