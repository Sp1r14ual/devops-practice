FROM python:3.12

WORKDIR /build
COPY app.py /build/app.py

# Имитация тяжёлых артефактов сборки, которые НЕ должны попасть в финальный образ
RUN dd if=/dev/zero of=/tmp/build_junk.bin bs=1M count=15 status=none \
    && echo "build-1.0.0" > /build/version.txt

# Задача 1: перепиши этот Dockerfile на multi-stage (AS builder -> python:3.12-alpine/slim),
# скопируй только app.py и version.txt через COPY --from=builder,
# создай non-root пользователя appuser и задай USER appuser!

WORKDIR /app
RUN cp /build/app.py /app/app.py && cp /build/version.txt /app/version.txt

CMD ["python3", "/app/app.py"]
