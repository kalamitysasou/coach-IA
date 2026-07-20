import os
import re
import unicodedata
from pathlib import Path
import requests
from dotenv import load_dotenv
from supabase import create_client

load_dotenv(Path(__file__).resolve().parent.parent / ".env")

EXECUTER = True  # exécution réelle — le script est maintenant en mode automatisé

supabase = create_client(os.environ["SUPABASE_URL"], os.environ["SUPABASE_SERVICE_KEY"])

# métier -> type_cible (doit correspondre aux valeurs acceptées par le CRM Lumine)
METIERS = {
    "plombier": "artisan",
    "electricien": "artisan",
    "macon": "artisan",
    "peintre en batiment": "artisan",
    "menuisier": "artisan",
    "serrurier": "artisan",
    "carreleur": "artisan",
    "chauffagiste": "artisan",
    "couvreur": "artisan",
    "paysagiste": "artisan",
    "coiffeur": "coiffeur",
    "estheticienne": "coiffeur",
    "barbier": "coiffeur",
    "restaurateur": "restaurateur",
    "traiteur": "restaurateur",
    "coach sportif": "coach",
    "coach de vie": "coach",
    "photographe": "photographe",
    "architecte interieur": "architecte",
    "decorateur interieur": "architecte",
    "consultant independant": "consultant",
}

# entreprises déjà vérifiées manuellement en session 1.3 (garde le résultat humain, plus fiable)
VERIFIES_AVEC_SITE = {"MON ELECTRICIEN A VELO", "REMY CASTAN"}
VERIFIES_SANS_SITE = {"LE PLOMBIER", "BAPTISTE LE PLOMBIER", "FERRER PAYSAGISTE",
                       "LES PAYSAGISTES DE BORDEAUX", "BARBIER COIFFEUR"}


def slug(nom: str) -> str:
    nom = unicodedata.normalize("NFKD", nom).encode("ascii", "ignore").decode()
    nom = re.sub(r"[^a-zA-Z0-9 ]", "", nom).strip().lower()
    return nom


def candidats_domaine(nom: str) -> list[str]:
    s = slug(nom).replace(" ", "")
    return [f"{s}.fr", f"{s}.com"] if s else []


def a_probablement_un_site(nom: str) -> str | None:
    for domaine in candidats_domaine(nom):
        try:
            r = requests.head(f"https://{domaine}", timeout=1.5, allow_redirects=True)
            if r.status_code < 400:
                return domaine
        except requests.RequestException:
            continue
    return None


prospects = []

for metier, type_cible in METIERS.items():
    reponse = requests.get(
        "https://recherche-entreprises.api.gouv.fr/search",
        params={"q": metier, "departement": "33", "per_page": 10},
    )
    donnees = reponse.json()

    for entreprise in donnees.get("results", []):
        if entreprise["nombre_etablissements"] != 1 or entreprise["etat_administratif"] != "A":
            continue

        nom = entreprise["nom_complet"]
        nom_court = nom.split(" (")[0]

        if nom_court in VERIFIES_AVEC_SITE:
            continue

        if nom_court in VERIFIES_SANS_SITE:
            statut_site = "aucun trouvé (vérifié manuellement)"
        else:
            domaine_trouve = a_probablement_un_site(nom_court)
            if domaine_trouve:
                continue  # site probable trouvé -> pas un prospect Lumine
            statut_site = "aucun domaine candidat ne répond (indicateur automatique, pas une certitude)"

        prospects.append({
            "nom": nom_court,
            "entreprise": nom_court,
            "activite": metier,
            "type_cible": type_cible,
            "statut_pipeline": "nouveau",
            "source": "autre",
            "notes": (
                f"Trouvé via agent de prospection Gironde (radar élargi). "
                f"{entreprise['siege']['code_postal']} {entreprise['siege']['libelle_commune']}. "
                f"Site web : {statut_site}."
            ),
        })

# Dédoublonnage contre le CRM
existants = supabase.table("prospects").select("entreprise").execute()
noms_existants = {p["entreprise"] for p in existants.data}
a_inserer = [p for p in prospects if p["entreprise"] not in noms_existants]

print(f"{len(prospects)} prospects qualifiés trouvés")
print(f"{len(prospects) - len(a_inserer)} déjà présents dans le CRM (ignorés)")
print(f"{len(a_inserer)} nouveaux à insérer :\n")
for p in a_inserer:
    print(f"- {p['entreprise']} ({p['activite']}) — {p['notes']}")

nb_ajoutes = 0

if not a_inserer:
    print("\nRien de nouveau à insérer aujourd'hui.")
elif EXECUTER:
    resultat = supabase.table("prospects").insert(a_inserer).execute()
    nb_ajoutes = len(resultat.data)
    print(f"\n{nb_ajoutes} prospects insérés dans le CRM Lumine.")
else:
    print("\nEXECUTER = False → rien n'a été écrit dans la base.")

# Journal de passage — alimente le flag affiché en haut de /prospection
if EXECUTER:
    supabase.table("agent_prospection_runs").insert({
        "nb_prospects_trouves": len(prospects),
        "nb_prospects_ajoutes": nb_ajoutes,
        "statut": "ok",
    }).execute()
