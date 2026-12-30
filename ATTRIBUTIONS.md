# Sources de données et licences

Le moteur IA n'utilise **aucune API d'IA externe**. Ses connaissances sur les villes viennent de données ouvertes, collectées par `ai-engine/data_pipeline/` et stockées localement avec leur source, leur URL et leur date.

| Source | Contenu utilisé | Licence |
|---|---|---|
| [Wikivoyage](https://www.wikivoyage.org) | descriptions, conseils, culture, transports | CC BY-SA 4.0 |
| [Wikipédia](https://fr.wikipedia.org) (français, anglais) | descriptions des monuments, plats et festivals | CC BY-SA 4.0 |
| [Wikidata](https://www.wikidata.org) | villes, pays, coordonnées, population | CC0 |
| [OpenStreetMap](https://www.openstreetmap.org/copyright) via Overpass, Nominatim et OSRM | lieux (attractions, restaurants, hébergements), horaires, coordonnées, distances routières | ODbL, © contributeurs OpenStreetMap |
| [Open-Meteo](https://open-meteo.com) | climat mensuel (archives) | CC BY 4.0 |

Les conseils, quartiers, spécialités et une partie des descriptions sont rédigés par l'équipe (source « Guide Trip Planner », fichier `ai-engine/data_pipeline/guide_src.py`).

Les budgets journaliers, meilleurs mois et durées de visite sont des **estimations par défaut** (colonne `is_estimate`), signalées comme telles à l'utilisateur. Une information absente est annoncée comme inconnue, jamais inventée.
