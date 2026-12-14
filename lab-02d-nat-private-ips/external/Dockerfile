FROM python:3.12-alpine

RUN apk add --no-cache bash curl iproute2

COPY app.py /opt/app.py
EXPOSE 8080
CMD ["python3", "/opt/app.py"]

