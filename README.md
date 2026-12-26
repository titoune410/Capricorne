# Capricorne

Laboratoire de recherche quantitative en Python pour **comparer automatiquement plusieurs hypothèses sur les mêmes données**. Le premier lot étudie les quatre heures qui suivent une chute du bitcoin. Il conserve les décisions écartées et les résultats défavorables.

**Version 0.1.0 · Simulation hors ligne · Python 3.10+ · Bibliothèque standard uniquement**

## Démarrage

Depuis la racine du dépôt, sur macOS ou Linux, sans installation de paquets ni clé API :

```bash
python3 -m unittest -v
python3 -m capricorne demo
```

Ouvrir le fichier `rapport.html` indiqué par la dernière commande dans un navigateur. La démonstration génère 365 jours de données **artificielles** à fréquence horaire. Les événements y sont provoqués pour exercer le moteur. Ces résultats ne renseignent pas sur la rentabilité d’une stratégie réelle.

Pour tester le même lot avec des coûts plus défavorables :

```bash
python3 -m capricorne demo --fee-bps 10 --slippage-bps 5 --lag 2
```

Pour importer des observations préparées selon le [contrat des données](data/README.md), fournir une borne de développement explicite :

```bash
python3 -m capricorne csv data/btc.csv --end 2025-12-31T23:00:00Z
```

Le fichier de marché de cet exemple est à fournir. Le moteur ne télécharge rien. Conserver la période de confirmation dans un emplacement séparé. La borne limite la lecture à une période donnée, sans empêcher de modifier cette limite manuellement.

## Expérience exécutée

À chaque heure UTC, une baisse d’au moins 2 % du milieu du carnet par rapport à l’heure précédente déclenche une occasion commune. Le moteur attend par défaut une heure entière, entre au prix vendeur majoré du glissement, puis sort quatre heures après l’entrée au prix acheteur minoré du glissement. La fenêtre est réservée à toutes les règles même si elles s’abstiennent.

| Code | Règle |
|---|---|
| B0 | Acheter chaque baisse admissible |
| B1 | Garder les liquidités |
| H01 | Dernier taux de financement disponible strictement au-dessus du 90ᵉ percentile des 90 jours précédents |
| H02 | Écart relatif du carnet inférieur ou égal à sa médiane sur les 24 heures antérieures |
| H03 | Baisse d’au moins 5 % en une heure du nombre de contrats ouverts |
| H04 | Conditions H01 et H02 réunies |

Le marché simulé est le comptant. Le financement du produit dérivé sert de signal, sans paiement imputé à la position. H05 à H12 sont des pistes documentées.

## Résultats et reprise

Chaque combinaison de version, données normalisées, paramètres et type de source produit un répertoire `runs/<identifiant>/`. Il contient :

- **rapport.html** — graphique, témoins, coûts et anomalies, consultables hors ligne.
- **resultats.json** — paramètres, empreinte du jeu d’entrée, nombre d’événements, synthèse des six règles et résultat sans le meilleur gain.
- **journal.csv** — une ligne par règle et événement complet, avec décision, horaires prévus et prix des exécutions.
- **exemple.csv** — données synthétiques dans le mode de démonstration.

Une relance identique réutilise le résultat s’il est intact. Un conflit d’écriture avec un résultat différent interrompt l’opération. Un autre jeu de paramètres produit un autre dossier. Le programme écrit les sorties d’un lot complet en une seule opération de renommage.

## Interprétation et limites

- Options par défaut de démonstration : 1 000 unités de capital, 100 par opération, 5 points de base de frais et 2 de glissement par côté, graine 41. Un point de base vaut 0,01 %. Ces conventions ne décrivent aucun tarif réel.
- Le résultat net retire les commissions, avec le glissement incorporé aux prix. Le recul maximal utilise le prix acheteur horaire et des frais de sortie simulés. Il peut manquer un creux intrahoraire. Les montants n’incluent ni fiscalité ni coûts fixes.
- Le témoin aléatoire donne la médiane de 501 tirages sans remise parmi les opérations de B0, au même nombre d’entrées. Ce repère descriptif ne corrige pas les comparaisons multiples. Il est omis si B0 a refusé des entrées.
- Les données manquantes bloquent l’agrégation des variantes concernées. Une quantité d’entrée insuffisante entraîne un refus, une sortie invendable interrompt le lot. Une fenêtre incomplète à la fin est comptée séparément.
- Ne pas sélectionner un modèle pour son meilleur résultat historique. La correction statistique, l’évaluation finale indépendante, les coûts fixes et le suivi fictif en temps réel restent à mettre en œuvre. Aucun ordre réel, portefeuille, secret ou appel à un service d’IA n’est nécessaire.

## Documentation

| Document | Contenu |
|---|---|
| [Bilan des approches précédentes](docs/bilan.md) | Enseignements sur la copie, les coûts et la sélection |
| [Carnet de recherche](docs/carnet.md) | 16 fiches et leurs limites |
| [Projets](docs/projets.md) et [hypothèses](docs/hypotheses.csv) | Les cinq modèles et douze pistes |
| [Architecture cible](docs/architecture.md) | Rôles de l’IA, du code et du contrôleur |
| [Protocole cible](docs/protocole.md) | Fenêtres, témoins, incertitude et décisions |
| [Sources](docs/sources.csv) | Articles, méthodes et dépôts de référence |
| [Feuille de route](docs/feuille-de-route.md) | Critères techniques pour la suite |

L’architecture et le protocole décrivent aussi des fonctions futures. Pour ajouter une règle, documenter son mécanisme et son témoin avant d’implémenter son calcul dans `capricorne/engine.py`. Ajouter un test de causalité, conserver les variantes abandonnées et changer la version du moteur si les calculs évoluent.
