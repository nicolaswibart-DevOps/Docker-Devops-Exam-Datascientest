#!/bin/bash

# Stoppe le script si une commande échoue (utile pour un pipeline de tests)
set -e

# Crée le dossier de logs sil n'existe pas (pour récupérer api_test.log)
mkdir -p logs

# Nettoie les anciens logs pour repartir propre
rm -f logs/api_test.log log.txt

# Construit les images des tests (via les Dockerfile) et lance tout le pipeline
# --abort-on-container-exit : arrête dès qu'un container (test) se termine
# --build : reconstruit les images si nécessaire
docker compose up --build --abort-on-container-exit

# Copie le résultat final demandé dans un fichier log.txt
# api_test.log est créé dans ./logs grâce au volume dans docker-compose.yml
if [ -f logs/api_test.log ]; then
  cp logs/api_test.log log.txt
fi

# Nettoie les containers/réseaux lancés par compose
docker compose down
