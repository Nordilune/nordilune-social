# Nordilune · publication automatique Instagram

- `calendrier.json` : un post par jour (date, image, légende). Modifier ici pour changer une légende.
- `images/` : visuels fabriqués automatiquement par `rendu/rendu.py` (workflow « Fabriquer les images »).
- `publier.py` : publie le post et la story du jour par l'API officielle Instagram.
- Workflow « Publication Instagram du jour » : tous les jours à 7 h 30 (Paris). Bouton « Run workflow » pour publier un jour précis à la main.
- Secrets nécessaires : `IG_TOKEN`, `IG_USER_ID` (Settings → Secrets and variables → Actions).
- La musique ne passe pas par l'API : à ajouter à la main dans l'appli si voulu.
