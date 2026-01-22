# Stage 1: Build
FROM python:3.11-slim as builder

WORKDIR /app

# Installer les dépendances
COPY requirements.txt .
RUN pip install --no-cache-dir --user -r requirements.txt

# Stage 2: Production
FROM python:3.11-slim

WORKDIR /app

# Créer un utilisateur non-root pour la sécurité
RUN useradd --create-home --shell /bin/bash appuser

# Copier les dépendances depuis le stage builder
COPY --from=builder /root/.local /home/appuser/.local

# S'assurer que les scripts Python sont dans le PATH
ENV PATH=/home/appuser/.local/bin:$PATH

# Copier le code source
COPY server.py .

# Changer vers l'utilisateur non-root
USER appuser

# Exposer le port
EXPOSE 5000

# Variables d'environnement par défaut
ENV ENVIRONMENT=development
ENV APP_VERSION=1.0.0
ENV PORT=5000

# Healthcheck
HEALTHCHECK --interval=30s --timeout=3s --start-period=5s --retries=3 \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:5000/health')" || exit 1

# Lancer l'application avec gunicorn
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "2", "server:app"]
