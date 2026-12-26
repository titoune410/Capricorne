# Quelles données faudrait-il pour étudier un rebond du bitcoin ?

Le [protocole proposé](protocole.md) distingue deux marchés. Le carnet au comptant servirait à estimer les prix d’achat et de vente. Le contrat perpétuel fournirait deux indices sur les positions des autres intervenants. La comparaison suppose de savoir ce qui était observable **au moment de la décision**.

| Question | Observations nécessaires | Limite si elles manquent |
|---|---|---|
| Le prix a-t-il baissé d’au moins 2 % en une heure ? | Meilleurs prix acheteur et vendeur aux deux instants, pour la même paire et la même plateforme | Une dernière transaction isolée peut donner un autre signal que le milieu du carnet. |
| À quel prix aurait-on pu acheter puis revendre ? | Offres de vente à l’entrée, offres d’achat à la sortie, quantités disponibles, heures des cotations et barème de frais | Un prix de clôture seul ne permet pas de savoir quelle quantité était accessible. |
| H01 · Le financement était-il élevé ? | Dernier taux déjà publié et historique comparable des 90 jours précédents, avec unités et fréquence des paiements | Un taux communiqué après la décision introduit une information future. |
| H02 · L’écart de prix était-il faible ? | Écart entre les deux meilleures offres rapporté à leur milieu, puis médiane des 24 heures antérieures | Une observation trop ancienne peut masquer un élargissement de l’écart. |
| H03 · Des positions ont-elles été fermées ? | Encours exprimé en contrats comparables à une heure d’intervalle, avec les dates de publication | Un encours en dollars peut baisser avec le cours sans diminution du nombre de contrats. |
| H04 · Les deux conditions sont-elles réunies ? | Données de H01 et H02 disponibles au même instant | Si une observation manque, la condition reste inconnue. |

## Exemple de chronologie

Une chute est observée à 14 h 00 UTC. Un taux calculé à 14 h 00 et publié à 14 h 03 ne peut pas justifier une décision de 14 h 00. Il faudrait employer le dernier taux déjà diffusé ou définir à l’avance une décision plus tardive et revoir le prix d’entrée en conséquence.

Il faut distinguer l’heure de l’événement, celle de sa publication et celle de sa réception. Une interruption de collecte doit rester visible. Une heure manquante ne permet de conclure ni à une absence de signal ni à un rendement nul.

## Sources à examiner

La fiche 09 du [carnet](carnet.md) recense les [archives OKX](https://www.okx.com/fr-fr/historical-data) et les [échantillons Tardis](https://docs.tardis.dev/downloadable-csv-files/overview). Un extrait d’une journée permettrait de comprendre les champs et leur fréquence. Pour comparer les variantes, il reste à établir la couverture continue commune, les interruptions, le coût d’accès et les droits d’usage. Aucune source n’est retenue à ce stade.
