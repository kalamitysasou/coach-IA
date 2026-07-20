import os
from pathlib import Path
from dotenv import load_dotenv
from supabase import create_client

load_dotenv(Path(__file__).resolve().parent.parent / ".env")

EXECUTER = True  # passe à True une fois l'aperçu validé

supabase = create_client(os.environ["SUPABASE_URL"], os.environ["SUPABASE_SERVICE_KEY"])

# Résultat de la recherche web manuelle du 2026-07-20 (lot 3/67 — dernier lot)
ENRICHISSEMENTS = {
    "LEA FRITHMANN": {
        "notes_ajout": "26 B Rue Paul Camelle, 33100 Bordeaux (L.F Architecte d'intérieur). Aucun téléphone trouvé.",
    },
    "PIERRE BARBIER": {
        "notes_ajout": "Nom trop générique pour identifier un contact fiable via recherche web.",
    },
    "DUBAI CARRELEUR": {
        "telephone": "07 82 41 50 24",
        "notes_ajout": "374 C Avenue du Maréchal de Lattre de Tassigny, 33600 Pessac. Bon prospect.",
    },
    "CARRELEURS DES DUNES": {
        "notes_ajout": "6 Allée des Dunes, 33470 Gujan-Mestras. Présent sur Facebook uniquement, téléphone non trouvé.",
    },
    "P.C.E.2.M PLOMBIER CHAUFFAGISTE DE L'ENTRE DEUX MERS": {
        "notes_ajout": "4 L'Evangile, 33420 Lugaignac (dirigeant : Victor-Manuel Gouveia-Texeira). Aucun téléphone trouvé.",
    },
    "ROBERT DON A EKAMOU": {
        "notes_ajout": "Chauffagiste indépendant à Bordeaux, profil AlloVoisins existant. Téléphone non affiché publiquement.",
    },
    "ROBIN GULBERT": {
        "telephone": "06 32 91 95 09",
        "email": "robingulbert.coachsportif@gmail.com",
        "site_web": "https://www.rg-coachsportif.com/",
        "notes_ajout": "⚠️ A déjà un site pro (rg-coachsportif.com) — probablement pas un prospect Lumine valide.",
    },
    "GLENN FARRUDJA": {
        "notes_ajout": "Coach à Libourne, profil LinkedIn existant. Aucun téléphone trouvé.",
    },
    "NICOLAS BUGNA": {
        "notes_ajout": "Exerce sous 'NB Coach Sportif', Villenave-d'Ornon. Aucun téléphone trouvé.",
    },
    "YOUCUT COIFFEUR": {
        "notes_ajout": "15 rue du Serpent, 33600 Pessac. Présent sur Planity uniquement, téléphone non affiché.",
    },
    "SYNDICAT DES ARTISANS COIFFEURS": {
        "notes_ajout": "⚠️ Il s'agit probablement d'un syndicat professionnel, pas d'un salon de coiffure — à vérifier, ce n'est peut-être pas un prospect pertinent.",
    },
    "SCI LA MACONNE": {
        "telephone": "05 56 23 98 50",
        "notes_ajout": "⚠️ Il s'agit d'une SCI (société civile immobilière de location), pas d'une entreprise de maçonnerie — probablement pas un prospect pertinent malgré le nom.",
    },
    "LES MACONS AQUITAINS": {
        "notes_ajout": "Mérignac (33700). Aucun téléphone trouvé.",
    },
    "JORDAN MACON": {
        "notes_ajout": "Aucun contact trouvé via recherche web (nom courant, aucune correspondance fiable en Gironde).",
    },
    "LES MACONS GIRONDINS": {
        "notes_ajout": "Aucune entreprise trouvée précisément sous ce nom à Artigues-près-Bordeaux — à vérifier.",
    },
    "LES MENUISIERS DU BASSIN": {
        "notes_ajout": "4 Boulevard du Pyla, 33260 La Teste-de-Buch. Aucun téléphone confirmé pour cette entité précise (attention à ne pas confondre avec 'Menuiserie du Bassin', entreprise différente).",
    },
    "LES PAYSAGISTES DE BORDEAUX": {
        "telephone": "05 59 70 57 35",
        "notes_ajout": "51 Rue Jean de Combret, 33620 Marsas. Bon prospect, pas de site (déjà vérifié manuellement).",
    },
    "CUROY.ESPACES.VERTS PAYSAGISTE": {
        "notes_ajout": "2070 Route des Sources, 33540 Landerrouet-sur-Ségur (gérant : Nicolas Curoy). Entreprise récente (2025), aucun téléphone trouvé.",
    },
    "LE CERCLE DES PHOTOGRAPHES CREATEURS": {
        "notes_ajout": "20 Chemin de Loursionne, Saint-Genès-de-Lombaud. Association loi 1901, aucun téléphone direct trouvé.",
    },
    "ARTISTE-ASSOCIE PHOTOGRAPHES": {
        "telephone": "05 56 05 71 23",
        "email": "contact@artiste-associe.com",
        "site_web": "https://www.artiste-associe.com/",
        "notes_ajout": "⚠️ A déjà un site pro (artiste-associe.com) — agence de 5 photographes, probablement pas un prospect Lumine valide.",
    },
    "MATTHIEU CHAZAL, LE PHOTOGRAPHE VOYAGEUR": {
        "notes_ajout": "⚠️ Association hommage (52 avenue Auzone, Le Bouscat) créée en 2025 — probablement pas un prospect commercial actif.",
    },
    "PLOMBIERS DU MEDOC": {
        "notes_ajout": "Le Temple (33680). Aucun contact fiable trouvé pour cette entreprise précise.",
    },
    "LEBON PLOMBIER": {
        "telephone": "06 84 10 25 34",
        "site_web": "https://www.lebonplombier33.fr/",
        "notes_ajout": "⚠️ A déjà un site pro (lebonplombier33.fr) — probablement pas un prospect Lumine valide.",
    },
    "PLOMBIER CAPIANNAIS": {
        "telephone": "06 19 71 24 65",
        "email": "plombiercapiannais@gmail.com",
        "site_web": "https://plombier-capiannais.fr/",
        "notes_ajout": "⚠️ A déjà un site pro (plombier-capiannais.fr) — probablement pas un prospect Lumine valide.",
    },
    "LA BRASSERIE DE LA LUNE": {
        "telephone": "05 47 79 84 67",
        "site_web": "https://www.brasserie-lalune.fr/",
        "notes_ajout": "⚠️ A déjà un site pro (brasserie-lalune.fr) — probablement pas un prospect Lumine valide.",
    },
    "LES BOULANGERS BIO D'ANATOLE": {
        "notes_ajout": "87 Quai des Queyries, Bordeaux — fait partie de l'écosystème Darwin. Aucun téléphone direct trouvé.",
    },
    "SERRURIER VITRIER PRAGMATIC MULTI SERVICES BORDEAUX ET METROPOLE": {
        "notes_ajout": "13 rue du Château, 33000 Bordeaux. Aucun téléphone trouvé.",
    },
    "BAPTISTE LE PLOMBIER": {
        "email": "Baptiste.le.plombier@gmail.com",
        "notes_ajout": "22 le Parc des Cèdres, 33370 Fargues-Saint-Hilaire. Email trouvé (domaine deviné, à vérifier), pas de site (déjà vérifié manuellement).",
    },
}

print(f"{len(ENRICHISSEMENTS)} prospects à enrichir\n")

for entreprise, champs in ENRICHISSEMENTS.items():
    existant = supabase.table("prospects").select("id, notes").eq("entreprise", entreprise).execute()
    if not existant.data:
        print(f"- {entreprise} : INTROUVABLE dans le CRM (ignoré)")
        continue

    ligne = existant.data[0]
    notes_ajout = champs.pop("notes_ajout", "")
    nouvelles_notes = f"{ligne['notes']} {notes_ajout}".strip() if notes_ajout else ligne["notes"]
    champs["notes"] = nouvelles_notes

    print(f"- {entreprise} : {champs}")

    if EXECUTER:
        supabase.table("prospects").update(champs).eq("id", ligne["id"]).execute()

if EXECUTER:
    print("\nMises à jour appliquées dans le CRM Lumine.")
else:
    print("\nEXECUTER = False → rien n'a été écrit dans la base.")
