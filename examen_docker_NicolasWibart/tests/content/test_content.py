import os, sys, requests

# -----------------------------
# CONTENT TEST
# Objectif :
# Vérifier que l'API de sentiment analysis fonctionne correctement.
#
# Pour chaque version du modèle (/v1 et /v2), on teste :
# - une phrase positive  -> score > 0
# - une phrase négative  -> score < 0
#
# On utilise le compte "alice" qui a accès aux deux versions.
# -----------------------------

# Nom du service API dans docker-compose.yml
api_address = "exam_api"
api_port = 8000

# Activation du log via variable d'environnement
log = (os.environ.get("LOG") == "1")

# Identifiants de test (imposés par l'énoncé)
username = "alice"
password = "wonderland"

# Cas de test :
# (endpoint, phrase, signe attendu)
# signe attendu =  1  -> score positif
# signe attendu = -1  -> score négatif
tests = [
    ("/v1/sentiment", "life is beautiful",  1),
    ("/v1/sentiment", "that sucks",        -1),
    ("/v2/sentiment", "life is beautiful",  1),
    ("/v2/sentiment", "that sucks",        -1),
]

# Variable globale : si un seul test échoue,
# le container devra être marqué en échec.
ok = True

for endpoint, sentence, expected_sign in tests:
    # Appel GET vers l'endpoint de sentiment
    r = requests.get(
        f"http://{api_address}:{api_port}{endpoint}",
        params={
            "username": username,
            "password": password,
            "sentence": sentence
        }
    )

    # On récupère directement le score depuis la réponse JSON.
    # L'énoncé indique que l'API renvoie un score :
    #   - score > 0 : sentiment positif
    #   - score < 0 : sentiment négatif
    score = r.json().get("score")

    # Vérification du signe du score
    success = (score * expected_sign > 0)

    ok = ok and success

    # Message simple et lisible 
    msg = f"""
Content test: {endpoint}
sentence="{sentence}"
score={score}
=> {'SUCCESS' if success else 'FAILURE'}
"""
    print(msg)

    # Écriture du log si LOG=1
    if log:
        open("api_test.log", "a").write(msg)

# Si au moins un test échoue, on termine le script avec un code d'erreur.
# Cela permet à Docker / Docker Compose de détecter un échec dans le pipeline CI/CD.
if not ok:
    sys.exit(1)
