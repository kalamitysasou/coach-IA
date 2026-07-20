import os
import re
import time
from pathlib import Path
from urllib.parse import urljoin

import requests
from dotenv import load_dotenv
from supabase import create_client

load_dotenv(Path(__file__).resolve().parent.parent / ".env")

EXECUTER = True  # passe à True une fois l'aperçu validé

supabase = create_client(os.environ["SUPABASE_URL"], os.environ["SUPABASE_SERVICE_KEY"])

FREE_BUILDERS = ["wix.com", "jimdo", "site123", "sites.google.com", "wordpress.com", "wixsite.com"]


def auditer_site(url: str) -> tuple[list[str], list[str]]:
    """Retourne (points_forts, points_a_ameliorer) pour un site donné."""
    if not url.startswith("http"):
        url = f"https://{url}"

    forces = []
    ameliorations = []

    try:
        debut = time.monotonic()
        r = requests.get(url, timeout=6, headers={"User-Agent": "Mozilla/5.0"})
        duree = time.monotonic() - debut
    except requests.RequestException:
        return [], ["Site injoignable au moment du test (à revérifier manuellement)"]

    html = r.text.lower()

    # HTTPS
    if r.url.startswith("https://"):
        forces.append("Utilise HTTPS")
    else:
        ameliorations.append("Pas de HTTPS (site non sécurisé)")

    # Vitesse
    if duree < 1.5:
        forces.append(f"Temps de réponse correct ({duree:.1f}s)")
    else:
        ameliorations.append(f"Temps de réponse lent ({duree:.1f}s)")

    # Mobile (balise viewport)
    if "name=\"viewport\"" in html or "name='viewport'" in html:
        forces.append("Balise viewport présente (adapté mobile)")
    else:
        ameliorations.append("Pas de balise viewport (probablement pas adapté mobile)")

    # Titre
    titre_match = re.search(r"<title[^>]*>(.*?)</title>", html, re.DOTALL)
    titre = titre_match.group(1).strip() if titre_match else ""
    if 10 <= len(titre) <= 65:
        forces.append("Balise <title> bien dimensionnée")
    elif titre:
        ameliorations.append(f"Balise <title> mal dimensionnée ({len(titre)} caractères)")
    else:
        ameliorations.append("Balise <title> absente")

    # Meta description
    if re.search(r'name=["\']description["\']', html):
        forces.append("Meta description présente")
    else:
        ameliorations.append("Pas de meta description (mauvais pour le référencement Google)")

    # H1
    if "<h1" in html:
        forces.append("Balise H1 présente")
    else:
        ameliorations.append("Pas de balise H1 (structure SEO faible)")

    # Constructeur gratuit détecté
    for builder in FREE_BUILDERS:
        if builder in html or builder in url.lower():
            ameliorations.append(f"Semble fait avec un outil gratuit ({builder}) — image parfois peu pro")
            break

    # Sitemap
    try:
        sitemap = requests.get(urljoin(url, "/sitemap.xml"), timeout=4)
        if sitemap.status_code == 200:
            forces.append("Sitemap.xml présent")
        else:
            ameliorations.append("Pas de sitemap.xml trouvé")
    except requests.RequestException:
        ameliorations.append("Pas de sitemap.xml trouvé")

    return forces, ameliorations


# Prospects ayant un site connu (les "Écarté" repérés en session précédente)
existants = supabase.table("prospects").select("id, entreprise, site_web, audit_technique").execute()
a_auditer = [p for p in existants.data if p["site_web"]]

print(f"{len(a_auditer)} prospects avec un site à auditer\n")

resultats = []
for p in a_auditer:
    forces, ameliorations = auditer_site(p["site_web"])
    resume = "Points forts : " + (", ".join(forces) if forces else "aucun détecté")
    resume += "\nÀ améliorer : " + (", ".join(ameliorations) if ameliorations else "rien de flagrant")
    resultats.append({"id": p["id"], "entreprise": p["entreprise"], "audit_technique": resume})
    print(f"--- {p['entreprise']} ({p['site_web']}) ---")
    print(resume)
    print()

if EXECUTER:
    for r in resultats:
        supabase.table("prospects").update({"audit_technique": r["audit_technique"]}).eq("id", r["id"]).execute()
    print(f"{len(resultats)} audits enregistrés dans le CRM Lumine.")
else:
    print("EXECUTER = False → rien n'a été écrit dans la base.")
