FROM python:3.11-slim
WORKDIR /srv
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
RUN python -c "from fastembed import TextEmbedding; TextEmbedding('BAAI/bge-small-en-v1.5', cache_dir='/srv/models')"
ENV FASTEMBED_CACHE_PATH=/srv/models
COPY . .
CMD uvicorn app.main:app --host 0.0.0.0 --port ${PORT:-8000}
