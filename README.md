# Capricorne

**Carnet de recherche sur l’évaluation automatique de stratégies de trading.** Capricorne rassemble des idées, les objections qu’elles soulèvent et les méthodes qui permettraient de les départager. Le projet est en phase de conception. Ce dépôt contient uniquement de la documentation.

## Quelle question cherche-t-on à résoudre ?

Quand on essaie beaucoup de stratégies, l’une d’elles peut arriver en tête par hasard. Comment reconnaître celles qui apportent quelque chose, une fois déduits les frais et le coût du délai d’exécution ?

L’idée centrale est de **comparer plusieurs règles à partir des mêmes occasions de marché**. Avant toute comparaison, il faudrait définir ce qu’on cherche à mesurer, recenser toutes les variantes et réserver une période indépendante pour la décision finale. Une campagne pourrait aboutir au rejet de toutes les propositions.

## Guide de lecture

| Pour… | Consulter |
|---|---|
| Comprendre les difficultés des essais précédents | [Bilan de la collecte et de la copie de transactions](docs/bilan.md) |
| Retrouver les essais chiffrés de Kiwi et Capricorne Copy | [Bilan du 16 novembre 2026](docs/archives/Bilan%20bots%20copy%20trading.md) · [Bilan du 20 décembre 2026](docs/archives/bilan-bots-copy-trading%20v2.md) |
| Retrouver les publications X, les études et leurs limites | [Carnet de recherche · 16 fiches](docs/carnet.md) et [index des 69 sources](docs/sources.csv) |
| Distinguer le projet de recherche des stratégies candidates | [Cinq modèles envisagés](docs/projets.md) et [douze hypothèses](docs/hypotheses.csv) |
| Examiner les outils existants et leurs limites | [Guide des dépôts GitHub](docs/depots.md) |
| Comprendre ce que l’IA pourrait proposer et ce qui devrait rester indépendant | [Architecture envisagée](docs/architecture.md) |
| Examiner un exemple de comparaison | [Données nécessaires](docs/donnees.md) et [protocole proposé](docs/protocole.md) |
| Voir les choix qui restent ouverts | [Feuille de route documentaire](docs/feuille-de-route.md) |

## Exemple de question à étudier

Après une baisse du bitcoin d’au moins 2 % en une heure, observe-t-on un rebond plus important dans les quatre heures suivantes quand le financement des contrats perpétuels est élevé ?

La [fiche 05](docs/carnet.md) inspire cette question. Le [protocole](docs/protocole.md) propose de comparer quatre filtres portant sur le financement, la liquidité, les contrats ouverts et la combinaison des deux premiers. Les références seraient l’achat systématique après chaque baisse admissible et la conservation des liquidités. Une sélection aléatoire du même nombre d’occasions aiderait à distinguer la qualité du filtre de la simple réduction du nombre d’achats.

**État des connaissances.** Les seuils restent à discuter. Aucune des douze hypothèses n’est validée ici sur des données de marché indépendantes. Les performances citées dans le carnet sont attribuées à leurs auteurs.

## Comment enrichir le carnet

Pour chaque nouvelle idée, conserver la source originale, distinguer l’affirmation de l’auteur des faits vérifiables, puis préciser la comparaison qui pourrait la réfuter. Si la publication est déjà référencée, compléter sa fiche en indiquant ce que la nouvelle information change.
