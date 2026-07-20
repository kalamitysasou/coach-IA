import os
from pathlib import Path
from dotenv import load_dotenv
from supabase import create_client

load_dotenv(Path(__file__).resolve().parent.parent / ".env")

EXECUTER = True  # passe à True une fois l'aperçu validé

supabase = create_client(os.environ["SUPABASE_URL"], os.environ["SUPABASE_SERVICE_KEY"])

# Résultat de la recherche web manuelle du 2026-07-20 (lot 2/67)
ENRICHISSEMENTS = {
    "KELLY BEE": {
        "notes_ajout": "Aucun contact trouvé via recherche web (nom trop générique pour être identifié avec certitude).",
    },
    "FREDERIC BARBIER": {
        "notes_ajout": "Salles (33770). Aucun contact trouvé via recherche web.",
    },
    "LES CARRELEURS DU MEDOC": {
        "notes_ajout": "Cantenac (33460). Listé sur BatiExpo, téléphone non affiché publiquement.",
    },
    "ALAIN JAGUE": {
        "notes_ajout": "63 Avenue Anatole France, 33160 Saint-Médard-en-Jalles. Téléphone masqué sur les annuaires.",
    },
    "LIONEL SCHWALB": {
        "notes_ajout": "Possible page Facebook 'Lionel Plombier Chauffagiste' à Andernos — non confirmé avec certitude, pas de téléphone direct.",
    },
    "TRISTAN LECOMTE": {
        "notes_ajout": "Aucun contact trouvé via recherche web.",
    },
    "DAVID ESTORT": {
        "notes_ajout": "Aucun contact trouvé via recherche web.",
    },
    "COIFFEUR DE LA GARE": {
        "telephone": "05 57 68 91 95",
        "notes_ajout": "⚠️ Candidat probable 'O Salon', 39 Avenue de la Gare, 33240 Saint-André-de-Cubzac — nom commercial différent, à vérifier avant d'appeler.",
    },
    "BARBIER COIFFEUR": {
        "telephone": "06 13 92 39 34",
        "notes_ajout": "117 Avenue de St Médard, 33320 Eysines. Bon prospect, pas de site.",
    },
    "RENO COIFFEUR": {
        "notes_ajout": "21 Rue Frère, 33000 Bordeaux (gérant : Ellias Renaud). Aucun téléphone trouvé.",
    },
    "CHARPENTIERS COUVREURS D AQUITAINE": {
        "telephone": "05 56 61 11 95",
        "notes_ajout": "5 Gibon, 33210 Castillon-de-Castets. Bon prospect.",
    },
    "FRANCOISE BRUNAUD": {
        "notes_ajout": "23 Rue Jules Massenet, 33160 Saint-Médard-en-Jalles. Aucun téléphone trouvé.",
    },
    "LES MACONS D'AQUITAINE": {
        "notes_ajout": "134 Cours Victor Hugo, 33000 Bordeaux. Aucun téléphone trouvé.",
    },
    "RK MENUISIER": {
        "notes_ajout": "57 Allée de l'Engoulevent, Parc de la Vignotte, 33127 Saint-Jean-d'Illac. Aucun téléphone trouvé.",
    },
    "GAS PAYSAGISTE": {
        "site_web": "https://gas-paysagiste.fr/",
        "notes_ajout": "⚠️ A déjà un site pro (gas-paysagiste.fr) — probablement pas un prospect Lumine valide.",
    },
    "FERRER PAYSAGISTE": {
        "notes_ajout": "5 Rue François Coli, 33290 Blanquefort (gérant : Adrien Ferrer). Aucun téléphone trouvé.",
    },
    "PASSION PHOTOGRAPHE": {
        "notes_ajout": "⚠️ Géré par Laurent Ghinzone, 2 Allée des Coquelicots, Le Barp. Signalé comme possiblement fermé sur un annuaire — à vérifier avant contact. Téléphone incomplet (06 84 35 77..).",
    },
    "LE PLOMBIER": {
        "notes_ajout": "Nom trop générique pour identifier un téléphone fiable parmi les nombreux plombiers de Lège-Cap-Ferret.",
    },
    "SUPER GRAAL": {
        "notes_ajout": "87 Quai de Queyries, Bordeaux — fait partie de l'écosystème Darwin (même adresse qu'Anatole). Activité réelle : cave coopérative. Aucun téléphone trouvé.",
    },
    "CATTARIN TRAITEUR": {
        "telephone": "05 56 62 53 72",
        "email": "vincent.cattarin@orange.fr",
        "notes_ajout": "48 route de la Brède, 33720 Saint-Michel-de-Rieufret. Bon prospect.",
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
