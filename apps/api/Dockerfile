FROM python:3.12-slim

WORKDIR /app

RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential libpq-dev ffmpeg \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt requirements-base.txt requirements-speech.txt .
# Pin CPU PyTorch first. Default Linux wheels pull CUDA + cuDNN (~1GB+) which this
# product never uses (STT_DEVICE=cpu). CPU index keeps image size and first build sane.
RUN pip install --no-cache-dir --index-url https://download.pytorch.org/whl/cpu \
      "torch>=2.2.0,<2.10" \
    && pip install --no-cache-dir -r requirements.txt

COPY . .

ENV PYTHONUNBUFFERED=1
EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
