FROM python:3.12

WORKDIR /app

# Проблема 1: копируется всё сразу (включая big_dump.bin и .env, ломая кэш pip install)
COPY . .
RUN pip install -r requirements.txt

CMD ["python3", "app.py"]
