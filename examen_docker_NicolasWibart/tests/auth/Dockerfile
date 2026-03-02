# Image Python légère, suffisante pour exécuter un script de test
FROM python:3.11-slim

# Dossier de travail à l'intérieur du container
WORKDIR /app

# Installation de la dépendance nécessaire pour appeler l'API HTTP
# (requests est utilisé dans le script de test)
RUN pip install --no-cache-dir requests

# Copie du script de test d'authentification dans l'image
COPY test_authentication.py /app/test_authentication.py

# Commande exécutée au démarrage du container :
# lance automatiquement le test d'authentification
CMD ["python", "/app/test_authentication.py"]