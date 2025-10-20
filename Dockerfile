# dépendances communes
FROM python:3.11-slim AS base
WORKDIR /app
COPY requirements-common.txt .
RUN pip install --no-cache-dir -r requirements-common.txt

# pipeline : contient seulement le code nécessaire pour exécuter la pipeline
FROM base AS pipeline
COPY src/ ./src/
ENTRYPOINT ["python", "src/main.py"]

# test : ajoute les fichiers de test et les dépendances nécessaires supplémentaires
FROM base AS test
COPY dev-requirements.txt .
RUN pip install --no-cache-dir -r requirements-tests.txt
COPY src/ ./src/
COPY tests/ ./tests/
ENTRYPOINT ["pytest", "-v", "--cov=src"]