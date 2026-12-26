# Gestion universitaire

Mini-application utilisée pour pratiquer Git et les stratégies de branchement.

## Fonctionnalités
- Création d'un étudiant
- Validation des informations (nom et e-mail obligatoires, e-mail normalisé)
- Numéro de téléphone facultatif (chiffres uniquement, préfixe `+` autorisé)
- Recherche d'étudiants par nom, insensible à la casse (`search_student`)
- Tests unitaires

## Exécution des tests
python -m unittest discover -s tests -v

Statut du projet : version stable, documentation mise à jour.

## Stratégie de branchement

Le projet suit **GitHub Flow** :

- `main` contient toujours une version stable, testée et livrable.
- Chaque évolution est développée dans une branche courte créée depuis `main` :
  - `feature/<description>` pour une fonctionnalité (ex. `feature/student-search`) ;
  - `fix/<description>` pour une correction ;
  - `docs/<description>` pour la documentation.
- Une branche est intégrée par une **Pull Request** vers `main`, après revue et tests.
- Fusion par **merge commit** (`--no-ff`) pour garder la trace de chaque intégration.
- La branche est supprimée (locale et distante) une fois fusionnée.
- Les versions stables sont marquées par un **tag annoté** suivant Semantic Versioning
  (`v1.0.0`, `v1.1.0`, ...).

## Règles de gouvernance

| Règle | Politique de l'équipe |
|---|---|
| Push direct sur `main` | Interdit : tout passe par une Pull Request |
| Pull Request | Obligatoire, avec description (besoin, fichiers modifiés, tests exécutés) |
| Approbation | Au moins une approbation d'un autre membre (auto-revue documentée si travail individuel) |
| Tests | `python -m unittest discover -s tests -v` doit réussir avant toute fusion |
| Conversations | Les remarques bloquantes doivent être résolues avant la fusion |
| Force push | Interdit sur `main` et sur les branches partagées |
| Suppression de `main` | Interdite |
| Secrets | Jamais commités : `.env` et `.env.*` sont ignorés par `.gitignore` |
| Messages de commit | Format Conventional Commits : `feat`, `fix`, `docs`, `test`, `refactor`, `chore` |

> Projet réalisé individuellement : certaines règles (approbation par un autre membre)
> ne peuvent pas être imposées techniquement par GitHub sur un dépôt personnel ;
> elles sont consignées ici comme politique d'équipe.
