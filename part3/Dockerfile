FROM python:3.11-slim

WORKDIR /app

COPY part1 part1
COPY part2 part2
COPY part3 part3

RUN pip install --no-cache-dir \
    -r part1/requirements.txt \
    -r part2/requirements.txt \
    -r part3/requirements.txt

ENV PYTHONPATH=/app

WORKDIR /app/part3

CMD ["python", "main.py"]
