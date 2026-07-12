# Roadmap — de zéro à Product Builder IA

Chaque case = une session de 45-60 min. On coche au fur et à mesure. Une session = un truc concret qui tourne à la fin, jamais juste de la lecture.

Cible fil rouge : **agent de prospection Lumine** — repérer les artisans/commerçants indépendants en Gironde sans site web, les qualifier, et préparer une approche personnalisée.

---

## Phase 0 — Fondations (3 sessions)

Objectif : être capable de lire/écrire un script Python simple et d'appeler une IA depuis du code (pas juste depuis un chat).

- [ ] **0.1 — Environnement de travail**
  Installer Python + VS Code (déjà en place), comprendre la différence entre un site statique (Lumine) et un script qui s'exécute (agent). Premier script : lire une liste d'entreprises fictives et l'afficher.
  *Concepts : terminal, exécuter un fichier `.py`, variables, `print`, listes.*

- [ ] **0.2 — Parler à une IA depuis du code**
  Créer une clé API Anthropic, faire le tout premier appel à Claude en Python (pas via le chat). Comprendre tokens, coût, ce qui différencie un appel API d'une conversation dans l'app.
  *Concepts : API, clé secrète (`.env`), requête/réponse, prompt.*

- [ ] **0.3 — Manipuler des données comme un pro**
  Boucler sur une liste d'entreprises, filtrer celles qui correspondent à un critère (ex : secteur d'activité), construire un dictionnaire par entreprise.
  *Concepts : boucles `for`, conditions `if`, listes de dictionnaires — la structure de données qu'on va utiliser pour chaque prospect.*

## Phase 1 — Le radar à prospects (4 sessions)

Objectif : un script qui sort une vraie liste d'entreprises en Gironde sans site web, en CSV, utilisable dès aujourd'hui dans ta prospection.

- [ ] **1.1 — Sources de données légales**
  Pourquoi on n'aspire pas Google Maps directement (ToS, risque de blocage/juridique) et ce qu'on utilise à la place : API SIRENE/INSEE (officielle, gratuite, toutes les entreprises françaises) + Google Places API (pour vérifier l'existence d'un site).
  *Concepts : API publique vs scraping, ce que dit la loi, quotas.*

- [ ] **1.2 — Récupérer les entreprises en Gironde**
  Script qui interroge l'API SIRENE : entreprises actives en Gironde, filtrées par secteur (artisans, commerces indépendants — cœur de cible Lumine).
  *Concepts : requêtes HTTP (`requests`), paramètres de filtre, pagination.*

- [ ] **1.3 — Détecter l'absence de site web**
  Croiser chaque entreprise avec Google Places API : a-t-elle un champ "site web" renseigné ? Marquer les prospects qualifiés.
  *Concepts : croiser deux sources de données, gérer les cas manquants/erreurs.*

- [ ] **1.4 — Export CSV exploitable**
  Sortir un fichier `prospects.csv` propre (nom, adresse, téléphone, secteur, statut site web) que tu peux ouvrir dans Excel/Sheets direct.
  *Concepts : écrire un fichier, format CSV, premier livrable réel.*

## Phase 2 — Ajouter l'intelligence (3 sessions)

Objectif : l'IA ne fait plus que discuter, elle traite et produit du contenu pour chaque prospect automatiquement.

- [ ] **2.1 — Enrichir chaque prospect avec l'IA**
  Pour chaque entreprise, demander à Claude un résumé de son activité probable et un angle d'approche pertinent.
  *Concepts : boucler des appels API, prompt réutilisable (template).*

- [ ] **2.2 — Générer les emails de prospection**
  Un brouillon d'email personnalisé par prospect, dans le ton Lumine (voir `CLAUDE.md` de Lumine — vocabulaire client, bénéfices, pas de jargon technique).
  *Concepts : prompt engineering, réutiliser le contexte métier dans le prompt.*

- [ ] **2.3 — Sortie structurée (JSON)**
  Demander à Claude de répondre en JSON structuré (pas en texte libre) pour pouvoir exploiter automatiquement chaque champ.
  *Concepts : structured output, parsing JSON, fiabiliser une chaîne de traitement.*

## Phase 3 — De script à agent autonome (4 sessions)

Objectif : comprendre ce qui différencie un agent d'un script, et en construire un qui décide et se souvient.

- [ ] **3.1 — C'est quoi un agent ?**
  Différence script séquentiel (fait toujours pareil) vs agent (décide quoi faire selon la situation, utilise des "outils"). Démo avec le concept de *tool use*.
  *Concepts : agent, tool calling, boucle de décision.*

- [ ] **3.2 — Construire l'agent orchestrateur**
  L'agent enchaîne seul : cherche → vérifie le site → qualifie → rédige l'email, en décidant quand passer à l'étape suivante.
  *Concepts : orchestration, tool use avec l'API Anthropic.*

- [ ] **3.3 — Mémoire et suivi**
  Stocker les prospects déjà traités (fichier JSON ou SQLite léger) pour ne jamais retraiter deux fois la même entreprise. Amorce d'un mini-CRM (lien avec le pipeline de prospection évoqué côté `puissance`).
  *Concepts : persistance, base de données légère, idempotence.*

- [ ] **3.4 — Exécution planifiée**
  L'agent tourne seul chaque semaine (tâche planifiée), sans que tu aies à le relancer à la main.
  *Concepts : automatisation, cron / tâche planifiée Windows.*

## Phase 4 — En faire un produit (3-4 sessions)

Objectif : sortir du script terminal, avoir un vrai outil visuel que tu ouvres et utilises.

- [ ] **4.1 — Dashboard visuel**
  Une interface simple (Streamlit — résultat visuel très rapide, idéal en kinesthésique) pour voir les prospects, leur statut, exporter.
  *Concepts : interface web sans tout coder à la main, lier backend Python à une UI.*

- [ ] **4.2 — Déploiement réel**
  Rendre l'outil accessible en dehors de ton PC (hébergement léger), pour l'utiliser depuis n'importe où.
  *Concepts : déploiement, variables d'environnement en production.*

- [ ] **4.3 — Boucle de feedback**
  Marquer un prospect comme "contacté" / "converti" depuis l'interface, pour mesurer ce que l'agent rapporte vraiment à Lumine.
  *Concepts : produit qui sert une métrique business réelle, pas juste une démo.*

## Phase 5 — Élargir & penser Product Builder (continu, au fil de l'eau)

Pas de sessions figées ici — on pioche selon tes envies une fois les fondations posées.

- [ ] Explorer d'autres briques IA : RAG (base de connaissances interrogeable), chatbot client, automatisation no-code (n8n/Make) vs code sur-mesure — savoir quand utiliser quoi
- [ ] Comparer les modèles/fournisseurs (Claude, GPT, Gemini, modèles locaux) et leurs cas d'usage
- [ ] MCP (Model Context Protocol) — connecter une IA à des outils/données externes proprement
- [ ] Réflexion produit : cet agent pourrait-il devenir un outil vendable à d'autres agences comme Lumine ? (customer discovery, MVP, pricing)
- [ ] Construire un portfolio de ce que tu as bâti — matière concrète pour une reconversion vers un poste de type AI Product Builder / consultante automatisation IA

---

## Comment on avance

Voir [CLAUDE.md](CLAUDE.md) pour la méthode pédagogique détaillée. En résumé : tu écris le code, je guide et explique — jamais l'inverse.
