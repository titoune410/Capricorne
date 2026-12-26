# Données horaires de développement

Le CSV doit contenir l’en-tête ci-dessous dans cet ordre. Séparateur virgule, décimales avec un point, UTF-8. Les deux lignes illustrent le format, elles ne constituent pas un historique suffisant.

```csv
timestamp,bid,ask,bid_size,ask_size,funding_at,funding_rate,open_interest
2024-01-01T00:00:00Z,42000,42001,0.2,0.3,2024-01-01T00:00:00Z,0.0001,152000
2024-01-01T01:00:00Z,42100,42101,0.4,0.1,,,151000
```

## Préparation

- Une seule paire et une seule plateforme par jeu de données. Le programme attend des observations à l’heure pile en UTC, triées, sans trous ni doublons. Convention de la version 0.1 : financement normalisé sur des intervalles fixes de huit heures, publié à l’heure pile. Les flux incompatibles demandent un autre adaptateur documenté.
- `timestamp` est l’heure à laquelle le cliché du carnet est disponible. Ne jamais utiliser un cours de clôture futur en lui donnant l’heure de début de sa bougie. Le moteur ne peut pas vérifier l’horodatage du fournisseur.
- `bid` et `ask` sont les meilleurs prix au comptant, strictement positifs avec bid ≤ ask. `bid_size` et `ask_size` sont les quantités en BTC accessibles à ces prix. Le moteur prend la totalité de sa taille prévue ou refuse, sans exécution partielle.
- `funding_at` et `funding_rate` sont renseignés uniquement à la publication. La date doit correspondre à la ligne. Le taux est décimal, soit 0.0001 pour 0,01 %. Aucun remplissage vers le passé. H01 et H04 demandent les 270 observations de financement précédant la dernière et la dernière observation âgée de moins de huit heures. Le percentile utilise le rang entier supérieur.
- `open_interest` est le nombre de contrats ouverts réellement connu à cet instant, dans une unité constante. Laisser vide si indisponible. Une valeur en dollars varie avec le prix et ne peut pas être substituée directement.
- Une cellule facultative inconnue est vide. Un taux nul est une observation valide. Les prix et quantités manquants ou non finis invalident le fichier.

## Coupure temporelle

Les 2 160 premières heures servent au préchauffage de toutes les règles. Prévoir au minimum 2 166 lignes pour un délai de 1 h et une détention de 4 h. Le délai est un nombre entier positif d’heures. Le modèle ne simule pas une latence de quelques secondes.

En mode CSV, l’option `--end` fixe la dernière ligne admissible incluse. La borne doit exister. Une heure postérieure marque la fin de la lecture du fichier trié. L’historique complet et la date de disponibilité doivent être vérifiés avant l’import.

## Essai sans téléchargement

Lancer `python3 -m capricorne demo`. Reprendre le chemin de son fichier `exemple.csv` à la place du chemin dans la commande suivante :

```bash
python3 -m capricorne csv chemin/vers/exemple.csv --end 2024-09-30T23:00:00Z
```

Le fichier reste artificiel après réimportation. En mode CSV, le programme étiquette la provenance « CSV fourni » et ne certifie pas l’origine du contenu.

Les entrées locales du répertoire data et les résultats de runs sont exclus du suivi Git. Ne publier ni identifiants, ni informations de compte, ni données dont la redistribution est interdite.
