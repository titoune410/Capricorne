# Feuille de route

## 0.1 · Livré en simulation

- Lecture d’un fichier horaire UTC, coupure temporelle, gestion des champs facultatifs.
- Générateur reproductible de données synthétiques.
- Deux références et quatre règles BTC évaluées par lots, avec coûts et délai.
- Journal par événement, comparaison aléatoire descriptive, résumé JSON et rapport HTML.
- Tests sur un choc connu, un champ futur, les trous, les frais, les refus et les relances.

## Prochaines étapes et critères de passage

| Priorité | Travail | Contrôle attendu |
|---|---|---|
| 1 | Adaptateur pour une source historique autorisée | Une journée reconstituée à la main et un bilan des trous sur le préchauffage de 90 jours |
| 2 | Registre durable des campagnes et des échecs techniques | Deux tentatives identiques, même campagne, deux traces d’exécution, aucun résultat écrasé |
| 3 | Exécution à granularité plus fine | Comparaison des prix réellement accessibles, du délai, de la profondeur et des coûts variables |
| 4 | Validation chronologique | Période de confirmation inaccessible au développement, fenêtres non chevauchantes, résultats des témoins publiés |
| 5 | Comparaisons multiples | Séries quotidiennes alignées, intervalles par blocs et correction documentée sur la famille complète |
| 6 | Suivi en temps réel sans ordre | Reprise après coupure et mesure des écarts entre exécutions simulées et cotations reçues |

Pour les phases suivantes, le laboratoire peut accepter de nouvelles règles déclaratives proposées par une IA. Évaluer les idées sur des données non utilisées pour les inventer. Les paramètres et seuils doivent être fixés avant la lecture des résultats.

## Reprise avec un assistant de développement

> Lis le README et le protocole. Lance les tests et la démonstration. Explique les règles disponibles et leurs limites. Travaille sur la première étape non réalisée, avec des données locales et une simulation hors ligne. Garde les tests existants et ajoute un cas qui échoue avant le correctif. N’utilise aucun compte de trading. Signale les données absentes et présente les résultats avant de changer les hypothèses.
