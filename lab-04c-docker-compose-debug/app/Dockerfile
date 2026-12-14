FROM python:3.12-alpine
WORKDIR /app
COPY cli.py /app/cli.py
EXPOSE 8000
ENTRYPOINT ["python3", "/app/cli.py"]
CMD ["--help"]
