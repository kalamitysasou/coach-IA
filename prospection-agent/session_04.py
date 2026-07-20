import os
import requests
from dotenv import load_dotenv
from supabase import create_client

load_dotenv()

EXECUTER = True  # passe à True une fois l'aperçu validé

supabase = create_client(os.environ["SUPABASE_URL"], os.environ["SUPABASE_SERVICE_KEY"])

metiers = ["plombier", "electricien", "paysagiste", "macon", "peintre en batiment", "coiffeur"]

# Résultat de la vérification manuelle faite en session 1.3 : entreprises confirmées AVEC un site
# (à exclure) et entreprises confirmées SANS site (site_web = "aucun trouvé").
verifies_avec_site = {"MON ELECTRICIEN A VELO", "REMY CASTAN"}
verifies_sans_site = {"LE PLOMBIER", "BAPTISTE LE PLOMBIER", "FERRER PAYSAGISTE",
                       "LES PAYSAGISTES DE BORDEAUX", "BARBIER COIFFEUR"}

TYPE_CIBLE_PAR_METIER = {
    "coiffeur": "coiffeur",
}

prospects = []

for metier in metiers:
    reponse = requests.get(
        "https://recherche-entreprises.api.gouv.fr/search",
        params={"q": metier, "departement": "33", "per_page": 10},
    )
    donnees = reponse.json()

    for entreprise in donnees["results"]:
        if entreprise["nombre_etablissements"] != 1 or entreprise["etat_administratif"] != "A":
            continue

        nom = entreprise["nom_complet"]
        nom_court = nom.split(" (")[0]  # enlève les sigles entre parenthèses

        if nom_court in verifies_avec_site:
            continue  # a déjà un site, pas un prospect Lumine

        verifie = nom_court in verifies_sans_site
        site_web_statut = "aucun trouvé (vérifié manuellement)" if verifie else "à vérifier"

        prospects.append({
            "nom": nom_court,
            "entreprise": nom_court,
            "activite": metier,
            "type_cible": TYPE_CIBLE_PAR_METIER.get(metier, "artisan"),
            "statut_pipeline": "nouveau",
            "source": "autre",
            "notes": (
                f"Trouvé via agent de prospection Gironde le 2026-07-13. "
                f"{entreprise['siege']['code_postal']} {entreprise['siege']['libelle_commune']}. "
                f"Site web : {site_web_statut}."
            ),
        })

# Dédoublonnage : on ne réinsère pas une entreprise déjà présente dans la table
existants = supabase.table("prospects").select("entreprise").execute()
noms_existants = {p["entreprise"] for p in existants.data}

a_inserer = [p for p in prospects if p["entreprise"] not in noms_existants]
deja_presents = len(prospects) - len(a_inserer)

print(f"{len(prospects)} prospects qualifiés trouvés")
print(f"{deja_presents} déjà présents dans le CRM (ignorés)")
print(f"{len(a_inserer)} nouveaux à insérer :\n")
for p in a_inserer:
    print(f"- {p['entreprise']} ({p['activite']}) — {p['notes']}")

if EXECUTER:
    resultat = supabase.table("prospects").insert(a_inserer).execute()
    print(f"\n{len(resultat.data)} prospects insérés dans le CRM Lumine.")
else:
    print("\nEXECUTER = False → rien n'a été écrit dans la base. Repasse à True pour insérer pour de vrai.")
