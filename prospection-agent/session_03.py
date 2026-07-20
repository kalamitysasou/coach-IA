import requests

metiers = ["plombier", "electricien", "paysagiste", "macon", "peintre en batiment", "coiffeur"]

prospects = []

for metier in metiers:
    reponse = requests.get(
        "https://recherche-entreprises.api.gouv.fr/search",
        params={"q": metier, "departement": "33", "per_page": 10},
    )
    donnees = reponse.json()

    for entreprise in donnees["results"]:
        if entreprise["nombre_etablissements"] == 1 and entreprise["etat_administratif"] == "A":
            prospects.append({
                "nom": entreprise["nom_complet"],
                "metier": metier,
                "commune": entreprise["siege"]["libelle_commune"],
                "code_postal": entreprise["siege"]["code_postal"],
                "siren": entreprise["siren"],
            })

print(f"{len(prospects)} prospects trouvés\n")
for p in prospects:
    print(f"- {p['nom']} ({p['metier']}) — {p['code_postal']} {p['commune']}")
