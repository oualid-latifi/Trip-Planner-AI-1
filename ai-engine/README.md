# Moteur IA — Trip Planner

Service Python (FastAPI) **interne** : le backend Spring l'appelle avec l'en-tête `X-Internal-Token`. Il ne se connecte à **aucune API d'IA externe** (ni payante, ni hébergée). Il est **sans état** entre deux requêtes : Spring fournit l'historique et le contexte à chaque appel.

```
Expo ──> Spring Boot ──(HTTP + X-Internal-Token)──> ai-engine (FastAPI)
              │                                         │
         PostgreSQL « tripplanner »            PostgreSQL « engine » + pgvector
        (utilisateurs, voyages,               (villes, lieux, culture, climat,
         conversations, contexte)              transports, passages de texte + vecteurs)
```

## Ce qu'il fait
- **Compréhension** : 14 intentions (classifieur scikit-learn sur des plongements multilingues FR/EN) + extraction d'entités par règles et correspondance floue (villes avec fautes, budgets, durées, mois, intérêts).
- **Dialogue** : machine à états à « slots » ; pose **une seule question** à la fois quand une information manque ; comprend « et là-bas ? » grâce au contexte.
- **Recherche** : similarité cosinus (pgvector `<=>` sur PostgreSQL, numpy sinon) sur des passages issus de Wikivoyage.
- **Recommandations** : score pondéré (intérêts 0,35 · budget 0,30 · saison 0,20 · durée 0,15) avec **raisons** affichées.
- **Itinéraires** : regroupement géographique, ordre au plus proche voisin, déjeuner/dîner, horaires OSM vérifiés (inconnu si non lisible), budget réparti. Modifications ciblées (« jour 2 plus tranquille », « remplace le musée », « moins cher », « ajoute un jour ») : seul ce qui est demandé change.
- **Honnêteté des données** : une information absente est annoncée comme inconnue ; budgets et durées par défaut sont marqués `is_estimate`. Ville inconnue → « je n'ai pas de données », jamais inventée.

## Installation (développement, SQLite)
Sous Windows, le plus simple : double-cliquer sur `LANCER_ASSISTANT.bat` (installe, charge les villes, lance le moteur).

```bash
cd ai-engine
python -m venv .venv && . .venv/bin/activate             # Windows : .venv\Scripts\activate
pip install -r requirements.txt
pip install -r requirements-ml.txt                       # sentence-transformers (+ torch) : requis pour la précision annoncée
cp .env.example .env                                     # INTERNAL_TOKEN identique à AI_ENGINE_TOKEN du backend

python -m data_pipeline.load --reset                     # facultatif : fait automatiquement au 1er démarrage du moteur
python -m training.evaluate                              # entraîne le classifieur (train+dev) et écrit data/intent_report.md
python -m uvicorn app.main:app --port 8000               # http://localhost:8000/docs
```
Sans `sentence-transformers`, le moteur retombe sur des n-grammes hachés (fonctionne, mais ≈ 74 % d'exactitude d'intentions au lieu de ≈ 90 %).

## Données : collecte et ajout d'une ville
```bash
python -m data_pipeline.collect            # 30 villes : Wikidata, Wikivoyage, Open-Meteo, Overpass (cache dans data/raw/, reprend où il s'est arrêté)
python -m data_pipeline.collect Marrakech  # une seule ville (utile quand Overpass était indisponible)
python -m data_pipeline.build              # nettoie, dédoublonne, valide -> data/dataset.json + data/quality_report.md
python -m data_pipeline.load --reset
python -m data_pipeline.add_city "Nom de la ville"   # ajoute une ville de bout en bout
```
Sources et licences : [../ATTRIBUTIONS.md](../ATTRIBUTIONS.md). Le collecteur s'identifie par un User-Agent générique et respecte une pause entre requêtes.

## API (toutes sous `/v1`, jeton requis ; `/health` est public)
| Méthode | Route | Rôle |
|---|---|---|
| GET | `/v1/cities?q=&country=&limit=&offset=` | recherche floue de villes |
| GET | `/v1/cities/{id}` | fiche d'une ville |
| POST | `/v1/chat` | message + historique + contexte → réponse, intention, suggestions, itinéraire éventuel |
| POST | `/v1/itineraries/generate` | itinéraire jour par jour + `reply` |
| POST | `/v1/itineraries/modify` | modification ciblée (422 `INSTRUCTION_NOT_UNDERSTOOD` si incompréhensible) |
| POST | `/v1/recommendations` | destinations classées avec raisons |

Erreurs : `{"error": {"code", "message", "details"}}`.

## Tests et mesures
```bash
python -m pytest -q tests                                # 48 tests (API, dialogue, réponses détaillées, unitaires)
python -m eval.smart_cases 8000                          # 104 questions réelles (français, darija, anglais) sur le moteur lancé
EMBEDDING_BACKEND=st python -m pytest -q tests           # idem avec sentence-transformers
python -m training.latency                               # latences mesurées
```
Scénarios couverts : ville inconnue, fautes de frappe, information manquante, question de suivi, budget très bas, voyage de 14 jours, comparaison, hors-sujet, FR/EN, modifications ciblées, jeton interne.

**Résultats mesurés** (machine de développement, voir [data/intent_report.md](data/intent_report.md) pour la matrice de confusion et l'historique complet) :
- Intentions, jeu de test séparé de 672 phrases : **90,3 %** (EN 93,8 %, FR 86,9 %). Le jeu est **synthétique** : sur de vrais utilisateurs, attendez moins.
- Latence (SQLite local, sentence-transformers, 3 × 10 messages et 3 × 5 itinéraires de 3 à 14 jours) : chat médiane 30 ms / max 60 ms ; itinéraire médiane 12 ms / max 33 ms (cibles : < 2 s et < 5 s). **Non mesurée sur PostgreSQL/pgvector ni dans Docker.**

## Réponses détaillées
| Fichier | Rôle |
|---|---|
| `data_pipeline/guide_src.py` | contenu rédigé par l'équipe : sites, conseils, quartiers, spécialités, fiches pratiques |
| `data_pipeline/guide.py` | complète avec Wikipédia, OpenStreetMap et OSRM -> `data/guide.json` |
| `data_pipeline/enrich.py` | fusionne le guide avec la base des lieux |
| `app/nlu/rules.py` | darija -> français, surnoms des villes, repérage de plusieurs sujets dans une question |
| `app/services/smart.py` | choisit la réponse, gère « encore », « oui », « et à Rabat ? » |
| `app/services/answers.py` | rédige les fiches (ville, lieu, repas, budget, trajet, comparaison…) |

Mettre à jour les données : `python -m data_pipeline.guide` puis `python -m data_pipeline.build`. Le moteur recharge la base tout seul au démarrage.

## Docker
`docker compose --profile full up -d --build` à la racine : PostgreSQL + pgvector, moteur IA (charge le jeu de données et entraîne au premier démarrage), backend. Le moteur n'expose aucun port.

## Limites connues
- Couverture : 20 villes marocaines, 981 lieux dont 162 sites décrits en français. La qualité varie (voir `data/quality_report.md`). Pour les autres villes, l'assistant répond qu'il n'a pas de données.
- Les prix sont des estimations par pays/catégorie, pas des tarifs réels ; les horaires viennent d'OSM quand ils existent et sont lisibles.
- Langues : français (réponses détaillées), darija en lettres latines (comprise, réponse en français), anglais (réponses plus courtes). L'arabe en lettres arabes n'est pas géré.
- Le moteur répond à partir de sa base et de règles : ce n'est pas un modèle génératif. Il dit qu'il ne sait pas quand l'information manque.
- Chemin PostgreSQL/pgvector et image Docker écrits mais **non exécutés** sur la machine de développement (Docker non lancé).
