# Image Python légère, suffisante pour exécuter un script de test
FROM python:3.11-slim

# Dossier de travail dans le container
WORKDIR /app

# Installation de la seule dépendance nécessaire
# (requests est utilisé pour appeler l'API)
RUN pip install --no-cache-dir requests

# Copie du script de test dans l'image
COPY test_authorization.py /app/test_authorization.py

# Commande exécutée au démarrage du container :
# lance automatiquement le test d'autorisation
CMD ["python", "/app/test_authorization.py"]
