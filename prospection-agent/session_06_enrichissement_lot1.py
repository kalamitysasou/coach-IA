import os
from pathlib import Path
from dotenv import load_dotenv
from supabase import create_client

load_dotenv(Path(__file__).resolve().parent.parent / ".env")

EXECUTER = True  # passe à True une fois l'aperçu validé

supabase = create_client(os.environ["SUPABASE_URL"], os.environ["SUPABASE_SERVICE_KEY"])

# Résultat de la recherche web manuelle du 2026-07-20 (lot de 20)
ENRICHISSEMENTS = {
    "F&BRUT ARCHITECTE D'INTERIEUR": {
        "site_web": "https://www.f-brut.fr/",
        "notes_ajout": "⚠️ A déjà un site pro (f-brut.fr) — probablement pas un prospect Lumine valide, à vérifier.",
    },
    "CECILE GOUGE - ARCHITECTE D INTERIEUR": {
        "telephone": "06 30 60 37 66",
        "site_web": "https://cecilegouge.fr",
        "notes_ajout": "⚠️ A déjà un site pro (cecilegouge.fr) — probablement pas un prospect Lumine valide.",
    },
    "MON BARBIER": {
        "telephone": "06 59 82 97 15",
        "notes_ajout": "28 Cours de la Marne, 33000 Bordeaux. Aucun site trouvé — bon prospect.",
    },
    "CARRELEURS DE BUCH": {
        "telephone": "06 61 82 29 67",
        "email": "eurl.cdb@gmail.com",
        "notes_ajout": "55 A Rue André Lesca, 33260 La Teste-de-Buch. Présent sur Facebook uniquement, pas de site — bon prospect.",
    },
    "AHMED BARGACH": {
        "notes_ajout": "Exerce sous le nom 'Neka Plombier Chauffagiste'. Téléphone non trouvé via recherche web — à rechercher autrement.",
    },
    "YANN FAVERGER": {
        "site_web": "https://www.yf-coachsportif.fr/",
        "notes_ajout": "⚠️ A déjà un site pro (yf-coachsportif.fr, marque 'YF Coach Sportif') — probablement pas un prospect Lumine valide.",
    },
    "JONATHAN COIFFEUR": {
        "telephone": "05 56 02 04 94",
        "notes_ajout": "70 Av. de la Libération Charles de Gaulle, 33110 Le Bouscat. Présent sur Planity/Fresha uniquement, pas de site — bon prospect.",
    },
    "MS COIFFEUR BARBIER": {
        "telephone": "05 56 96 40 10",
        "email": "contact@mistersandbarber.com",
        "site_web": "https://www.mistersandbarber.com/",
        "notes_ajout": "⚠️ A déjà un site pro sous le nom 'Misters & Barber' — probablement pas un prospect Lumine valide.",
    },
    "MAEL COUVREUR": {
        "notes_ajout": "140 Av Jean Jaurès, 33600 Pessac. Aucun contact ni site trouvé via recherche web.",
    },
    "ARTISAN P. BORDELAIS ELECTRICIEN": {
        "notes_ajout": "Entreprise en anonymisation sur les annuaires publics — aucun contact trouvable via recherche web.",
    },
    "CELINE GAUYAC": {
        "notes_ajout": "2 allée Paul Valery, Le Barp. Aucun contact trouvé via recherche web.",
    },
    "LA MACONNE": {
        "notes_ajout": "Nom correspond à un lieu-dit à Montagne (33570) ; aucune entreprise de maçonnerie identifiable à cette adresse via recherche web.",
    },
    "LE COMPAGNON DU MENUISIER": {
        "notes_ajout": "Aucune présence en ligne trouvée du tout (bon signe pour Lumine, mais aucun contact trouvable via recherche web).",
    },
    "AT PAYSAGISTE": {
        "notes_ajout": "Aucune présence en ligne trouvée sous ce nom précis via recherche web.",
    },
    "LIZZET BARTHEL": {
        "notes_ajout": "Activité déclarée : création artistique (pas peinture bâtiment à proprement parler). Téléphone non trouvé via recherche gratuite.",
    },
    "MELANIE CASSANDRE PHOTOGRAPHE": {
        "telephone": "06 47 94 39 79",
        "email": "melanie.danede@gmail.com",
        "site_web": "https://www.melaniecassandre.fr/",
        "notes_ajout": "⚠️ A déjà un site pro (melaniecassandre.fr) — probablement pas un prospect Lumine valide.",
    },
    "PLOMBI-CHAUFF": {
        "notes_ajout": "11 Avenue Guy Celerier, 33138 Lanton. Téléphone masqué sur les annuaires ('afficher le numéro') — non récupérable via recherche gratuite.",
    },
    "ANATOLE RESTAURATEURS EN TRANSITION": {
        "notes_ajout": "87 Quai des Queyries, Bordeaux — fait partie de l'écosystème Darwin (anatole.darwin.camp), déjà assez visible en ligne. Téléphone non trouvé.",
    },
    "LE PETIT SERRURIER A VELO": {
        "site_web": "https://www.serrurierdepannagebordeaux.com/",
        "notes_ajout": "⚠️ A déjà un site pro (marque 'P'tit Serrurier à Vélo') — probablement pas un prospect Lumine valide.",
    },
    "CUIS'IN TRAITEUR": {
        "notes_ajout": "71 Cours Édouard Vaillant, 33300 Bordeaux. Aucun contact ni site trouvé via recherche web.",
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
