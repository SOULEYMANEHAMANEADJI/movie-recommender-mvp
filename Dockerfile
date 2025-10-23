# Dockerfile multi-stage pour CinéMatch
# Image optimisée pour production

# Stage 1: Builder
FROM python:3.13-slim as builder

WORKDIR /app

# Installer les dépendances système
RUN apt-get update && apt-get install -y \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Copier les requirements
COPY requirements.txt .

# Installer les dépendances Python
RUN pip install --no-cache-dir --user -r requirements.txt

# Stage 2: Production
FROM python:3.13-slim

WORKDIR /app

# Copier les dépendances installées
COPY --from=builder /root/.local /root/.local

# Copier le code de l'application
COPY app.py .
COPY .streamlit .streamlit/
COPY *.csv ./

# S'assurer que les scripts sont dans le PATH
ENV PATH=/root/.local/bin:$PATH

# Exposer le port Streamlit
EXPOSE 8501

# Healthcheck
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:8501/_stcore/health || exit 1

# Lancer l'application
CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
