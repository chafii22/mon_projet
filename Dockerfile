FROM python:3.10

WORKDIR /app

COPY . /app

RUN pip install --no-cache-dir flask gunicorn

CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "2", "src.app:app"]
