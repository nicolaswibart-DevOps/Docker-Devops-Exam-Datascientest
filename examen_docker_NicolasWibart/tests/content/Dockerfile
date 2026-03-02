# Image Python légère, suffisante pour exécuter un script de test
FROM python:3.11-slim

# Dossier de travail à l'intérieur du container
WORKDIR /app

# Installation de la dépendance nécessaire pour appeler l'API HTTP
# (la librairie requests est utilisée dans le script de test)
RUN pip install --no-cache-dir requests

# Copie du script de test de contenu dans l'image
COPY test_content.py /app/test_content.py

# Commande exécutée au démarrage du container :
# lance automatiquement le test de contenu
CMD ["python", "/app/test_content.py"]
