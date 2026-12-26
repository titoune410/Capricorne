# Protocole proposé pour le premier lot

> Proposition à discuter. Les numéros de fiches renvoient au [carnet](carnet.md) et les codes H01 à H12 au [catalogue des hypothèses](hypotheses.csv).

**Version de travail.** Tous les seuils ci-dessous sont des conventions de recherche à arrêter avant l’essai. Aucun chiffre n’est issu d’une optimisation sur BTC. Les idées du carnet sont confrontées au même scénario pour isoler l’effet de chaque filtre. Les règles H02 à H04 et les conventions de prix au comptant sont des propositions ajoutées pour ce dossier.

## 1 · Un événement commun

- Sur une seule place et une seule paire BTC au comptant, prendre le milieu des meilleurs prix acheteur et vendeur connus à la fin de chaque heure UTC. Rejeter les observations trop anciennes selon une tolérance déclarée. Calculer le rendement sur la dernière heure.
- Un recul d’au moins 2 % définit un événement. Bloquer les événements suivants jusqu’à la fin de la fenêtre commune, qui inclut le délai d’entrée et les quatre heures de détention, même pour les variantes qui n’achètent pas. Ne jamais sélectionner la première chute en examinant les suivantes.
- **B0, témoin principal.** À chaque événement admissible, simuler un achat de même taille au premier prix vendeur accessible après le délai défini. Revendre quatre heures après l’entrée au prix acheteur accessible, avec le même modèle de délai. Limiter la taille par la profondeur et le capital disponible.
- **B1, témoin secondaire.** Conserver les liquidités. Pour distinguer un avantage de sélection d’une baisse mécanique de l’exposition, ajouter des sous-échantillons aléatoires de B0 ayant la même fréquence d’entrée, avec tirages et graines enregistrés.

## 2 · Variantes à comparer automatiquement

| Code | Règle à appliquer à chaque événement | Interprétation à vérifier |
|---|---|---|
| H01 | Dernier taux de financement publié du perpétuel BTC supérieur au 90ᵉ percentile des valeurs disponibles sur les 90 jours antérieurs, en excluant ce dernier taux. | L’endettement des acheteurs avant une chute pourrait amplifier la correction. |
| H02 | Écart entre prix vendeur et acheteur, rapporté au milieu, au plus égal à sa médiane des 24 heures précédentes. | Un carnet redevenu négociable pourrait réduire le coût du rebond. |
| H03 | Dernier encours de contrats ouverts, en nombre de contrats comparables, en baisse d’au moins 5 % sur une heure. | La fermeture de positions pourrait réduire la pression vendeuse. Une baisse de l’encours n’identifie pas la cause. |
| H04 | H01 et H02 vrais au même instant. | La combinaison de tension préalable et de liquidité ajoute-t-elle quelque chose à chaque filtre isolé ? |

L’encours de H03 doit être disponible historiquement avec un horodatage exploitable. S’il manque, suspendre H03 et conserver H01, H02 et H04 si les autres séries sont complètes. Ne pas remplacer un taux publié par une valeur finale recalculée plus tard. Uniformiser les conventions de durée du financement. Documenter les jours sans historique suffisant.

L’exécution étant au comptant, les paiements du perpétuel n’entrent pas dans le résultat de ce lot. Pour l’expérience séparée H05, ils constituent un flux de trésorerie à comptabiliser.

## 3 · Séparer exploration et décision

1. **Avant tout calcul**, enregistrer les hypothèses, le marché, les versions, le risque commun, les frais, le seuil de délai, le nombre maximal de variantes, le critère principal, le niveau d’incertitude et les conditions d’arrêt. Inscrire aussi les tentatives manuelles.
2. **Contrôler la qualité** sur un petit fragment réservé à la préparation. Vérifier la chronologie, les doublons, les trous et la profondeur. Une seule journée sert au contrôle technique. Elle ne suffit pas pour produire les 90 jours de référence.
3. **Réserver la fin de l’historique** avant de tester. Proposition initiale de 70 % de développement et 30 % de confirmation dans l’ordre du temps, sous réserve d’une profondeur suffisante. À l’intérieur des 70 %, déplacer la fenêtre de validation vers l’avant. Retirer les observations dont la période de résultat chevauche la suivante.
4. **Comparer toutes les variantes** sur les mêmes dates admissibles. Distinguer une décision volontaire de rester liquide d’une absence de données. Sur les périodes sans position et avec données valides, le résultat de trading est nul.
5. **Ouvrir la période finale une seule fois pour le groupe figé.** Toute modification ultérieure crée une autre campagne, à confirmer sur de nouvelles observations. Si le test est indécis, prévoir la prochaine échéance de revue avant d’observer le résultat suivant.

## 4 · Mesurer ce qui reste après les coûts

**Résultat d’un achat comptant** = quantité revendue × prix de sortie obtenu − quantité achetée × prix d’entrée obtenu − commissions et autres frais directs. Tenir compte du solde si l’exécution est partielle. Ne pas soustraire une seconde fois un écart ou un glissement déjà incorporé au prix.

**Résultat du projet** = somme des résultats nets − coûts supplémentaires de données, calcul et IA. Rapporter le résultat au capital réellement mobilisé, en comptant les périodes sans exposition. Pour chaque famille, préciser la monnaie, la méthode de conversion et l’absence éventuelle d’impôt dans la simulation.

**Critère principal proposé.** Écart de rendement net quotidien moyen face à B0 sur le même calendrier, avec une limite commune de capital. Présenter en parallèle le gain net face aux liquidités, le gain par événement et le résultat face aux tirages de fréquence comparable. Un gain relatif peut coexister avec une perte absolue.

**Risques et robustesse.** Publier le nombre d’événements indépendants, l’exposition, le pire recul depuis un sommet, les pertes extrêmes, la médiane, le temps en position et la part du gain venant des meilleurs événements. Recalculer sans les meilleurs gains lorsque l’effectif le permet. Expliquer une forte concentration avant de conclure. Tester des délais et frais plus défavorables, sans choisir le scénario le plus favorable après coup.

**Incertitude.** Employer des blocs temporels plutôt que de mélanger des observations liées. Proposer un intervalle à 95 % et consigner la taille des blocs. Si plusieurs variantes concourent, appliquer le test SPA à la famille complète sur les pertes quotidiennes alignées, puis une procédure adaptée comme StepM pour attribuer un résultat individuel. Fixer les paramètres avant lecture. Un échantillon trop court, même avec un Sharpe élevé, reste indéterminé.

## 5 · Contrôles à prévoir pour une future simulation

| Contrôle | Résultat attendu |
|---|---|
| Valeur future injectée artificiellement | Rejet avant de calculer la performance |
| Prix aléatoires sans signal, plusieurs répétitions | Pas de sélection systématique. Examiner le taux de fausses alertes. |
| Signal synthétique connu et assez fort | Le moteur retrouve l’effet voulu sur des observations distinctes |
| Cotation absente ou quantité invendable | Incident visible, aucun prix de sortie fictif avantageux |
| Hausse des commissions à flux d’ordres constant | Le résultat net ne doit pas augmenter |
| Interruption suivie d’une reprise | Aucun doublon, résultat identique avec les mêmes données et graines |

## 6 · Décision finale de campagne

- **Bloqué.** Donnée indispensable ou contrôle technique manquant. Corriger la cause et conserver la trace.
- **Rejeté.** La règle échoue au critère économique figé ou son gain dépend d’un prix impossible à obtenir.
- **Indéterminé.** Incertitude trop grande, événements insuffisants ou résultat dépendant d’un petit nombre d’observations.
- **Suivi fictif.** Les contrôles techniques, économiques et statistiques prévus sont franchis. Figer la règle et simuler les nouvelles observations au fil du temps. Trente jours peuvent servir de premier point d’étape. La fréquence des événements détermine la durée réellement nécessaire.

Aucun de ces statuts ne lance un ordre réel. Le scénario évoquant 1 000 idées puis 0 à 3 survivantes était une illustration, sans fréquence attendue ni objectif de production.
