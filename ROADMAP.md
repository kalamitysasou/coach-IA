# Roadmap — de zéro à Product Builder IA

Chaque case = une session de 45-60 min. On coche au fur et à mesure. Une session = un truc concret qui tourne à la fin, jamais juste de la lecture.

Cible fil rouge : **agent de prospection Lumine** — repérer les artisans/commerçants indépendants en Gironde sans site web, les qualifier, et préparer une approche personnalisée.

---

## Phase 0 — Fondations (3 sessions)

Objectif : être capable de lire/écrire un script Python simple et d'appeler une IA depuis du code (pas juste depuis un chat).

- [x] **0.1 — Environnement de travail**
  Installer Python + VS Code (déjà en place), comprendre la différence entre un site statique (Lumine) et un script qui s'exécute (agent). Premier script : lire une liste d'entreprises fictives et l'afficher.
  *Concepts : terminal, exécuter un fichier `.py`, variables, `print`, listes.*

- [ ] **0.2 — Parler à une IA depuis du code** *(en pause — voir note)*
  Créer une clé API Anthropic, faire le tout premier appel à Claude en Python (pas via le chat). Comprendre tokens, coût, ce qui différencie un appel API d'une conversation dans l'app.
  *Concepts : API, clé secrète (`.env`), requête/réponse, prompt.*
  *Note (2026-07-12) : bloqué sur "credit balance too low" côté compte Anthropic. Sandrine ne souhaite pas ajouter de crédit pour l'instant → on a sauté à la Phase 1, entièrement gratuite. À reprendre quand elle voudra investir quelques euros (coût réel très faible avec Haiku, à chiffrer avant de lui redemander).*

- [ ] **0.3 — Manipuler des données comme un pro**
  Boucler sur une liste d'entreprises, filtrer celles qui correspondent à un critère (ex : secteur d'activité), construire un dictionnaire par entreprise.
  *Concepts : boucles `for`, conditions `if`, listes de dictionnaires — la structure de données qu'on va utiliser pour chaque prospect.*

## Phase 1 — Le radar à prospects (4 sessions)

Objectif : un script qui sort une vraie liste d'entreprises en Gironde sans site web, en CSV, utilisable dès aujourd'hui dans ta prospection.

- [x] **1.1 — Sources de données légales**
  Pourquoi on n'aspire pas Google Maps directement (ToS, risque de blocage/juridique) et ce qu'on utilise à la place : `recherche-entreprises.api.gouv.fr`, l'API publique officielle (basée sur SIRENE), gratuite, sans clé requise.
  *Concepts : API publique vs scraping, ce que dit la loi, quotas.*

- [x] **1.2 — Récupérer les entreprises en Gironde**
  Script qui interroge l'API sur plusieurs métiers (plombier, électricien, paysagiste, maçon, peintre, coiffeur), filtre les entreprises mono-établissement et actives → 29 vrais prospects Gironde obtenus. *Découverte en route : une recherche sans mot-clé remonte de grosses enseignes nationales plutôt que des indépendants locaux — un mot-clé métier + filtre mono-établissement règle le problème.*
  *Concepts : requêtes HTTP (`requests`), paramètres de filtre, boucle sur plusieurs recherches, dictionnaires.*

- [x] **1.3 — Détecter l'absence de site web**
  Vérification manuelle initiale sur 8/29 prospects (5/8 qualifiés). Puis automatisation 100% gratuite sans Google Places : test de noms de domaine probables (nom d'entreprise → `.fr`/`.com`) en requête HTTP directe — pas de scraping, pas de compte à créer. Moins fiable qu'une vraie API mais suffisant comme premier filtre.
  *Concepts : croiser deux sources de données, heuristique vs certitude, requêtes HTTP directes (`requests.head`).*

- [x] **1.4 — Intégration directe dans le CRM Lumine** *(dépassé le plan initial — CSV remplacé par une vraie intégration)*
  Au lieu d'un simple CSV, le script écrit directement dans la table `prospects` de production (Supabase) via la clé `service_role`, avec dédoublonnage. 68 prospects réels insérés et visibles dans `/prospection`. Au passage : découverte et correction d'un décalage de schéma préexistant sur cette table (voir `Lumine/admin-crm/migrations/fix_prospects_table.sql`), et d'une confusion entre deux projets Supabase (Lumine et seldImmobilier partagent la même base) qui empêchait l'affichage des prospects — corrigé en ajoutant l'email admin de Sandrine dans `profiles`.
  *Concepts : clé service_role vs anon, RLS (Row Level Security), mode aperçu avant écriture (`EXECUTER = True/False`), lire un schéma de base de données avant d'écrire dedans, débogage d'un problème de permissions.*

- [x] **1.5 — Flag "dernier passage de l'agent" + enrichissement contact**
  Nouvelle table `agent_prospection_runs` journalisant chaque exécution (date, nombre trouvé/ajouté), affichée en badge sur `/prospection`. Puis enrichissement manuel des 67 prospects (recherche web par entreprise) : téléphone/email pour ~15, et découverte que 12 avaient en réalité déjà un site pro que l'heuristique automatique (session 1.3) n'avait pas su détecter (nom commercial différent du nom légal SIRENE) — limite importante à connaître de cette méthode gratuite.
  *Concepts : journal d'exécution (logging), enrichissement de données, limites d'une heuristique automatique face à la réalité du terrain.*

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

- [x] **3.4 — Exécution planifiée**
  Tâche planifiée Windows "Lumine - Agent Prospection" : tous les lundis à 8h, `session_05_agent_complet.py` tourne seul et ajoute les nouveaux prospects au CRM. Limite : ne se déclenche que PC allumé + session ouverte. Logs dans `prospection-agent/log.txt`.
  *Concepts : automatisation, tâche planifiée Windows (`schtasks`), rendre un script indépendant du dossier d'exécution (`Path(__file__)`).*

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
