# Questions à trancher avant tout développement

Le travail actuel consiste à documenter les choix possibles. L’ordre ci-dessous sert à repérer les questions qui pourraient rendre les suivantes inutiles.

| Étape | Question ouverte | Document à compléter |
|---|---|---|
| 1 · Objectif | Quelle comparaison rendrait une stratégie intéressante et quel résultat ferait abandonner la piste ? | [Projets](projets.md) et [hypothèses](hypotheses.csv) |
| 2 · Faisabilité | Sur quelles dates les prix accessibles, les quantités et les signaux sont-ils disponibles ensemble ? Quels sont les coûts et les droits d’usage des données ? | [Besoins en données](donnees.md) |
| 3 · Comparaison | Quels témoins, délais, frais et limites d’exposition retenir pour toutes les variantes ? | [Protocole](protocole.md) |
| 4 · Solidité | Combien d’essais autoriser ? Comment traiter les observations liées et isoler la période de confirmation ? | [Protocole](protocole.md) et fiches 01 et 10 du [carnet](carnet.md) |
| 5 · Outils | Quelles fonctions sont déjà couvertes par des outils existants ? Quelles limites subsistent ? | [Dépôts](depots.md) et [architecture](architecture.md) |

## Décisions encore ouvertes pour l’exemple BTC

- **Marché.** Choisir une plateforme, une paire au comptant et le contrat perpétuel qui fournirait les indicateurs. Vérifier leurs périodes de cotation communes.
- **Délais et coûts.** Documenter un délai plausible entre observation et achat, puis un scénario moins favorable. Éviter de compter deux fois l’écart entre les prix d’achat et de vente.
- **Qualité des observations.** Fixer l’ancienneté maximale des cotations et des indicateurs. Si l’encours historique manque, signaler que H03 est bloquée.
- **Conclusion.** Préciser le nombre minimal d’événements indépendants et l’écart net qui justifierait de poursuivre. Un résultat imprécis doit pouvoir rester indéterminé.

## Suivi des décisions

Dans la fiche concernée, noter la date, la question, les sources consultées, les objections, la décision et ce qui la ferait réexaminer. Conserver les pistes abandonnées avec leur motif pour éviter de les redécouvrir sous un autre nom.
