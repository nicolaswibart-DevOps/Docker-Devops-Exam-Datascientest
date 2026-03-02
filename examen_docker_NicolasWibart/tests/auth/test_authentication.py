import os, sys, requests

# -----------------------------
# AUTHENTICATION TEST
# Objectif :
# Vérifier que l'endpoint /permissions gère correctement
# l'identification des utilisateurs (username / password).
# -----------------------------

# Nom du service API défini dans docker-compose.yml.
# En Docker Compose, le nom du service sert de hostname.
api_address = "exam_api"
api_port = 8000

# LOG est une variable d'environnement.
# os.environ renvoie des chaînes de caractères,
# donc on compare à "1" et non à 1.
log = (os.environ.get("LOG") == "1")

# Liste des cas de test :
# (username, password, code HTTP attendu)
tests = [
    ("alice", "wonderland", 200),      # utilisateur valide
    ("bob", "builder", 200),           # utilisateur valide
    ("clementine", "mandarine", 403)   # identifiants invalides
]

# Variable globale : si un test échoue,
# le container doit être marqué en échec.
ok = True

for u, p, expected in tests:
    # Appel GET sur /permissions avec les paramètres requis
    r = requests.get(
        f"http://{api_address}:{api_port}/permissions",
        params={"username": u, "password": p}
    )

    status = r.status_code

    # Vérification du code HTTP retourné
    success = (status == expected)
    ok = ok and success

    # Message de sortie 
    msg = f"""
Authentication test: /permissions
user={u} pass={p}
expected={expected} got={status}
=> {'SUCCESS' if success else 'FAILURE'}
"""
    print(msg)

    # Si LOG=1, on écrit une trace dans le fichier api_test.log
    # Le fichier est partagé entre containers via un volume Docker.
    if log:
        open("api_test.log", "a").write(msg)

# En CI/CD, un test qui échoue doit faire échouer le container.
# Un code de sortie non nul indique une erreur à Docker / Compose.
if not ok:
    sys.exit(1)
