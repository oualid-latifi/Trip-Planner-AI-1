# Répartition du projet entre les 4 membres

Cette répartition reprend la section 6 du cahier des charges (version 2.0). Deux choix ont changé pendant le projet : l'API Gemini est remplacée par un moteur IA interne, et l'application est écrite en JavaScript au lieu de TypeScript.

## PARTIE 1 – Gestion des utilisateurs et des voyages

Responsable : **Elmehdi Eddareiy** · Branche : `feature/auth-trips`

Objectif : Développer l'authentification et le module de gestion des voyages.

### Travail Backend

- Projet Spring Boot, PostgreSQL et migrations Flyway de base.
- Entités User et Trip.
- Spring Security et JWT.
- API d'inscription, de connexion, de profil et de mot de passe.
- API CRUD et archivage des voyages.
- Contrôle des permissions d'accès.

### Travail Frontend

- Écrans d'inscription et de connexion.
- Accueil et profil.
- Liste et détails des voyages.
- Formulaires de création et de modification.

### Compléments

- Blocage après des échecs de connexion répétés.
- Révocation des anciens jetons au changement de mot de passe.
- Origines web autorisées (CORS) et secret JWT hors du dépôt.
- Retour à l'écran de connexion quand la session expire.
- Système de design commun et adaptation au navigateur (`mobile/src/ui`).

### Dossiers concernés

- backend : auth, user, security, trip, common, config
- mobile : screens/auth, screens/trips, context, ui, utils

Résultat attendu : Inscription, connexion, profil, création, modification et suppression des voyages.

## PARTIE 2 – Intelligence artificielle et planification intelligente

Responsable : **Maarous Yasser** · Branche : `feature/ai-assistant`

Objectif : Développer l'assistant capable de générer et de modifier les programmes de voyage.

### Travail Backend

- Moteur IA interne en Python (FastAPI), à la place de l'API Gemini.
- Compréhension des demandes : intentions, villes, budgets, dates.
- Génération et modification des itinéraires.
- Validation des réponses et enregistrement après confirmation.
- Historique, erreurs, délais d'attente et limite de requêtes.

### Travail Frontend

- Interface de conversation et historique.
- Formulaire de génération.
- Affichage des programmes proposés.
- Demandes de modification avec confirmation.
- Suggestions de destinations.

### Compléments

- Recherche dans les textes et recommandations selon le budget.
- Entraînement et évaluation du classifieur d'intentions.
- Confirmation protégée contre le double enregistrement.
- Prise en compte d'une ville refusée et réponse en français par défaut.

### Dossiers concernés

- ai-engine : app, training, eval, tests
- backend : ai, RateLimit
- mobile : screens/ai, aiApi

Résultat attendu : Génération, conversation, modification et sauvegarde structurée d'itinéraires.

## PARTIE 3 – Itinéraires, cartographie et gestion des dépenses

Responsable : **Oualid Latifi** · Branche : `feature/itinerary-budget`

Objectif : Gérer les activités, visualiser les déplacements et suivre le budget.

### Travail Backend

- Entités ItineraryDay, Activity, Expense et ExpenseShare.
- API CRUD des activités et des dépenses.
- Total des dépenses, budget restant et statistiques par catégorie.
- Calcul des remboursements.
- Données géographiques.

### Travail Frontend

- Programme quotidien et formulaires d'activité.
- Carte, marqueurs et position GPS.
- Écran budget et formulaire de dépense.
- Graphiques et écran des remboursements.

### Compléments

- Conversion de devises et recalcul après changement de devise.
- Décalage des journées après changement de date.
- Export du programme en PDF et photos d'activités.
- Confirmation d'une dépense identique.

### Dossiers concernés

- backend : itinerary, expense, currency, export, TripChangeService
- mobile : screens/itinerary, screens/map, screens/expenses

Résultat attendu : Activités, carte, dépenses, budget restant, graphiques et remboursements.

## PARTIE 4 – Partage, collaboration, notifications et mode hors ligne

Responsable : **Omar Samma** · Branche : `feature/collaboration-offline`

Objectif : Permettre à plusieurs personnes d'organiser un voyage ensemble.

### Travail Backend

- TripMember, invitations, rôles et permissions.
- WebSocket et synchronisation des changements.
- Firebase Cloud Messaging et notifications.
- Synchronisation hors ligne et gestion des conflits.

### Travail Frontend

- Participants et invitations.
- Modifications en temps réel.
- Centre de notifications et notifications push.
- Stockage local SQLite, consultation hors ligne et synchronisation.

### Compléments

- Rappels d'activités selon l'heure du Maroc.
- Retrait d'un membre : codes annulés et flux temps réel coupé.
- Base locale pour la version navigateur.
- Données des destinations (`ai-engine/data_pipeline`), avec Yasser.
- Docker Compose et intégration continue (GitHub Actions).

### Dossiers concernés

- backend : collaboration, notification, websocket, sync
- mobile : screens/collaboration, notifications, sync, database, services/sync
- ai-engine/data_pipeline, docker-compose.yml, .github

Résultat attendu : Invitations, temps réel, notifications, consultation et modifications hors ligne.

## Règles communes

- Chaque membre teste et documente son module, et présente sa partie à la soutenance.
- Les fichiers communs (common, client API, navigation) se modifient après concertation.
- Travail sur la branche dédiée, fusion vers develop, puis main.
