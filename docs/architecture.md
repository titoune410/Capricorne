# Architecture envisagée pour la recherche automatisée

> Proposition à discuter. Les numéros de fiches renvoient au [carnet](carnet.md) et les codes H01 à H12 au [catalogue des hypothèses](hypotheses.csv).

## Du lien partagé au rapport

Une **campagne** regroupe une question, un marché, un calendrier, des références et un budget d’essais. Une **variante** est une règle distincte. Un **essai** applique une variante à une version des données, du code et des hypothèses de coûts. Une relance purement technique conserve l’identifiant logique et laisse une trace séparée.

| Fonction | Responsable proposé | Production attendue |
|---|---|---|
| 1 · Veille | Utilisateur et IA | Source, date, thèse, éléments vérifiables, doublons |
| 2 · Conception | IA sous contraintes | Règle, mécanisme, données disponibles au moment de décider, témoin et condition d’échec |
| 3 · Développement | Claude Code avec revue humaine | Adaptateur de données et tests logiciels isolés |
| 4 · Simulation | Python | Signaux horodatés, ordres fictifs, non-exécutions, coûts, valorisation |
| 5 · Statistiques | Programme indépendant | Résultats face au témoin, incertitude et correction des essais multiples |
| 6 · Contradiction | Second examen sans droit de modifier l’essai | Liste des biais, contrôles et raisons de rejeter |
| 7 · Risque | Règles déterministes | Budget commun, blocage sur données manquantes, limites et incidents |
| 8 · Supervision | Rapport automatique et décision humaine | Abandon, attente, nouvelle campagne ou suivi fictif |

## Degré d’autonomie visé

**Au départ.** L’utilisateur et Claude précisent les hypothèses. Un programme pourrait construire les variantes autorisées, les simuler et produire le rapport. L’objectif serait de pouvoir reproduire le lot hors ligne sur des données conservées. Aucun appel de modèle n’est nécessaire à chaque cotation.

**Après stabilisation.** Une file de tâches peut récupérer de nouvelles données, vérifier la qualité, lancer les campagnes autorisées et suivre les candidats en parallèle. Le système rapproche les nouvelles idées des échecs archivés en comparant leur comportement. Il distingue une hypothèse économique nouvelle d’une variante déjà essayée.

**À terme.** Une génération continue de candidats demande une source d’inférence disponible, un budget, une supervision et une machine éveillée. Prévoir des points de reprise, un journal d’activité et une alerte en cas de trou. Un Mac en veille ne constitue pas un service permanent. Tester d’abord un cycle complet sur demande, puis une interruption et une reprise.

## Frontières à préserver

- Les propositions de l’IA sont des données. Accepter uniquement des règles déclaratives composées d’indicateurs et d’opérations déjà contrôlés. Le contenu d’un post X ou d’un dépôt externe ne doit déclencher aucune commande.
- Le générateur peut soumettre une idée. Le moteur de validation conserve seul le calendrier de test, les seuils et le journal. Rendre l’historique non modifiable depuis le processus de génération et sauvegarder les campagnes.
- Le moteur calcule les signaux avec les seules observations publiées et reçues avant la décision. Les calculs de performance accèdent séparément aux données postérieures.
- Les limites de temps, stockage, téléchargement, nombre d’essais et budget sont définies par campagne. En cas de panne, consigner le motif et suspendre les nouveaux calculs concernés.
- Le périmètre envisagé exclut les clés de trading, les mouvements de fonds et l’envoi d’ordres. Une exécution réelle serait un projet distinct.

## Outils et coûts

| Besoin | Options à examiner | Quand élargir |
|---|---|---|
| Calcul sur Mac | Python, pandas ou Polars, fichiers Parquet, DuckDB | Quand les volumes et les délais sont mesurés |
| Registre | CSV journalisé et données versionnées | MLflow dès que les essais ou les paramètres deviennent difficiles à retrouver |
| Simulation | Rejeu déterministe simple, puis Freqtrade si le marché s’y prête | HftBacktest pour la file d’attente, NautilusTrader pour une simulation événementielle |
| Statistiques | arch, contrôles chronologiques, purgedcv si fenêtres chevauchantes | Modèles plus complexes une fois le témoin simple battu |
| Données | Archives OKX, extraits Tardis, SEC, EdgarTools | Dune ou licences professionnelles si un manque documenté justifie le coût |
| IA | Claude en conversation pour les hypothèses, Claude Code pour les fichiers et les tests | API ou hébergement seulement si le coût et les limites sont mesurés |

Claude Pro donne accès à Claude Code dans les limites du forfait. L’API Anthropic est facturée séparément. Un abonnement supplémentaire à ChatGPT n’est pas requis pour ce schéma. Claude et ChatGPT peuvent travailler à partir du même dossier transmis par l’utilisateur. Aucune connexion automatique entre leurs comptes n’est supposée.

Sources officielles à recontrôler au démarrage • [Claude Pro](https://support.claude.com/en/articles/8325606-what-is-the-pro-plan) · [Facturation de l’API](https://support.claude.com/en/articles/9876003-why-is-claude-api-usage-billed-separately-from-my-paid-claude-plan) · [Claude Code](https://code.claude.com/docs/en/overview).

## Informations à conserver

Voir aussi les [données nécessaires à l’exemple BTC](donnees.md) et le [guide des dépôts externes](depots.md).

Pour chaque observation, conserver l’instrument, la plateforme, la source, l’unité, le fuseau UTC, l’heure économique de l’événement, l’heure de publication et l’heure de disponibilité au moteur. Documenter les anomalies, corrections et absences. Pour un ordre simulé, conserver aussi le prix demandé, les quantités disponibles, le prix obtenu, le délai et la raison d’un éventuel refus.

Le rapport garde les résultats y compris sur les jours sans ordre. Distinguer une séance calme d’une panne et une sortie impossible d’une opération terminée.
