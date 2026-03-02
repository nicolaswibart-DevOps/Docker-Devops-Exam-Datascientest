import os, sys, requests

# -----------------------------
# AUTHORIZATION TEST
# Objectif :
# Vérifier que les droits d'accès aux endpoints sont respectés.
#
# - alice a accès à /v1/sentiment et /v2/sentiment
# - bob a accès uniquement à /v1/sentiment
# -----------------------------

api_address = "exam_api"
api_port = 8000

# Activation du log via variable d'environnement
log = (os.environ.get("LOG") == "1")

# Les endpoints /v1/sentiment et /v2/sentiment
# nécessitent obligatoirement une phrase ("sentence").
# Même si on ne teste pas le contenu ici,
# on doit fournir une phrase valide pour atteindre la logique d'autorisation.
sentence = "life is beautiful"

# Cas de test :
# (endpoint, username, password, code HTTP attendu)
tests = [
    ("/v1/sentiment", "alice", "wonderland", 200),
    ("/v2/sentiment", "alice", "wonderland", 200),
    ("/v1/sentiment", "bob", "builder", 200),
    ("/v2/sentiment", "bob", "builder", 403),  # bob doit être refusé sur v2
]

ok = True

for endpoint, u, p, expected in tests:
    # Appel GET sur l'endpoint de sentiment avec tous les paramètres requis
    r = requests.get(
        f"http://{api_address}:{api_port}{endpoint}",
        params={"username": u, "password": p, "sentence": sentence}
    )

    status = r.status_code
    success = (status == expected)
    ok = ok and success

    msg = f"""
Authorization test: {endpoint}
user={u}
expected={expected} got={status}
=> {'SUCCESS' if success else 'FAILURE'}
"""
    print(msg)

    # Écriture du log si LOG=1
    if log:
        open("api_test.log", "a").write(msg)

# Si au moins un test échoue, on termine le script avec une erreur.
# Cela permet à Docker Compose de détecter un échec dans le pipeline.
if not ok:
    sys.exit(1)
