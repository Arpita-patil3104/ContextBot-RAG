FROM python:3.12-slim

WORKDIR /app

ENV PYTHONUNBUFFERED=1
ENV PYTHONDONTWRITEBYTECODE=1

RUN apt-get update && \
    apt-get install -y --no-install-recommends \
    build-essential libgomp1 && \
    rm -rf /var/lib/apt/lists/*

COPY requirements-docker.txt .

RUN pip install --no-cache-dir torch --index-url https://download.pytorch.org/whl/cpu

RUN pip install --no-cache-dir \
    -r requirements-docker.txt

COPY chatbot.py llm.py rag.py ingest.py init_db.py ./
COPY chainlit.md ./
COPY .chainlit/ .chainlit/
COPY RAG/documents/ RAG/documents/

EXPOSE 8000

CMD ["python", "-m", "chainlit", "run", "chatbot.py", "--host", "0.0.0.0", "--port", "8000", "--headless"]