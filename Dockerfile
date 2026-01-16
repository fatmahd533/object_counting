# 1. Image de base avec Python
FROM python:3.10-slim

# 2. Installer les dépendances système
RUN apt-get update && apt-get install -y \
    build-essential \
    libglib2.0-0 \
    libsm6 \
    libxext6 \
    libxrender-dev \
    && rm -rf /var/lib/apt/lists/*

# 3. Définir le dossier de travail
WORKDIR /app

# 4. Copier le code source dans le conteneur
COPY . /app

# 5. Mettre à jour pip et installer les dépendances Python
RUN pip install --upgrade pip
RUN pip install opencv-python-headless ultralytics

# 6. Exécuter ton script Python (remplace "object_counting.py" si besoin)
CMD ["python", "object_counting.py"]
