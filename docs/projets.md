# Du laboratoire aux stratégies candidates

> Document de conception. Le [README](../README.md) distingue les fonctions disponibles en version 0.1 des étapes à venir. Les numéros de fiches renvoient au [carnet](carnet.md).

## Cinq modèles, trois fonctions distinctes

Le modèle 5 est le projet principal. Les modèles 1, 3 et 4 fournissent des questions de marché à tester en série. Le modèle 2 répartirait le risque entre stratégies à un stade ultérieur. Les codes H01 à H12 du catalogue des hypothèses désignent les hypothèses individuelles.

### M5 · Laboratoire automatisé • Priorité immédiate

**But.** À partir d’une observation, générer un groupe restreint de règles explicites, automatiser leurs tests, documenter leurs échecs et publier un rapport. Une campagne peut se terminer sans candidat.

**Livrable minimum.** Un jeu de données versionné, trois règles concurrentes au moins, un témoin, un journal complet, une évaluation indépendante et un rapport de décision. Les huit rôles envisagés sont des fonctions logicielles. Une seule personne, un interpréteur Python et une IA de développement peuvent en assurer les premiers essais.

**Critère de réussite.** Les résultats sont reproductibles et une règle qui exploite artificiellement le futur est détectée. Un redémarrage ne duplique aucun essai. Une amélioration n’est reconnue que sur un échantillon distinct, après coûts. Voir les fiches 01 à 03, 09 et 10.

### M1 · Chutes rapides et rebonds • Premier lot

**Hypothèse économique.** Des ventes forcées pourraient entraîner un mouvement excessif de courte durée. Une chute peut aussi refléter une information durable. La baisse de prix seule ne prouve aucune liquidation.

**Expérience.** Travailler d’abord sur BTC, en utilisant les données des contrats perpétuels comme signaux et le marché au comptant pour simuler l’achat. Comparer les règles H01 à H04. Le carnet d’origine envisageait aussi l’exécution sur perpétuel. Cette dernière devient une expérience distincte avec ses propres coûts et risques.

**Mesures à distinguer.** Le financement et la baisse de l’encours peuvent servir d’indices. Pour attribuer un rebond à des liquidations, il faudrait des observations directes de ces liquidations. En leur absence, décrire uniquement la relation observée avec le filtre.

**Extension.** ETH et SOL pourront fournir des tests de transfert sans réajuster les paramètres de BTC. Éviter de compter trois chutes synchrones comme trois événements indépendants.

**Décision.** Retirer un filtre si les gains nets ne s’améliorent pas face au témoin à risque comparable. Si les intervalles sont trop larges, conserver le statut indéterminé. Fiches 05, 09 à 11.

### M3 · Financement couvert • Deuxième famille

**Idée.** Simuler un achat au comptant et une vente simultanée de la même quantité économique sur un contrat perpétuel, quand le financement anticipé favorise la position vendeuse. Les deux positions réduisent l’exposition à la direction du prix. La prime d’un contrat à échéance et les paiements périodiques d’un perpétuel sont des objets différents.

**Mesure.** Additionner les variations de valeur des deux jambes et les paiements effectivement encaissés ou versés. Retirer frais, glissement, intérêts et coûts fixes. Diviser par le capital total immobilisé, réserve de marge comprise. Comparer aux liquidités et à une couverture permanente.

**Abandon.** Si l’écart disparaît sous des coûts exécutables ou si une jambe peut rester ouverte sans protection crédible, interrompre cette piste. Tester un retournement du taux, un retard d’exécution, la liquidation et une interruption de la plateforme. Voir [le fonctionnement et les risques décrits par OKX](https://www.okx.com/en-eu/help/xi-arbitrage), puis H05 et la fiche 11. Le produit reste théorique sans examen des conditions d’accès en France.

### M4 · Déclarations publiques de dirigeants • Deuxième marché

**Idée.** Repérer deux dirigeants différents annonçant des achats inhabituels de la même entreprise en cinq séances. Les cinq séances et la détention de vingt séances sont des conventions proposées à figer.

**Chronologie.** Récupérer les Form 4, les amendements et la première heure de disponibilité publique. Entrer seulement après la publication du second achat. Le code P peut couvrir un achat privé. Examiner la nature de l’opération, les plans récurrents et les historiques trop courts. Claude peut extraire les éléments justifiés par une référence au formulaire.

**Comparaison.** Opposer les achats groupés aux achats isolés avec exposition au secteur, capitalisation et liquidité comparables. Mesurer aussi la dispersion, la médiane et les sommes effectivement plaçables. Un effet présent avant publication ou inaccessible après frais conduit à écarter la règle. Fiche 14 et H06.

### M2 · Allocation selon le régime • Étape conditionnelle

**Idée.** Si plusieurs stratégies ont tenu séparément, vérifier si une mesure de tendance ou de volatilité disponible à l’instant de décision améliore leur combinaison. Comparer une allocation fixe à une adaptation simple. Une réduction d’exposition peut suffire.

**Précaution.** Définir les régimes sans connaître leur durée future. Évaluer les changements tardifs, les fausses alertes, le coût de rotation, les expositions communes et les pertes simultanées. Un modèle à états cachés ou un classifieur complexe ne se justifie qu’après comparaison avec une règle transparente.

**Décision.** Si le résultat ne s’améliore pas à risque comparable sur des périodes inédites, garder la combinaison la plus simple. Fiches 04, 07 et 13, H09.

## Autres pistes à garder en réserve

- **H07 et H08 · Tendance des actions.** Comparer le signal publié à son comportement ultérieur puis à d’autres pays. Vérifier la faisabilité d’un portefeuille acheteur avec les titres effectivement disponibles. Les séries académiques théoriques peuvent inclure des positions vendeuses.
- **H10 · Veto de l’IA.** Comparer le même flux d’occasions avec règles seules, veto IA et veto aléatoire de même fréquence. Compter aussi les gains manqués et les coûts du modèle.
- **H11 · Adresses Solana.** À rouvrir seulement si l’on peut observer les prix après alerte et reconstituer les échanges multiétapes. Sélectionner les adresses avant la période de suivi.
- **H12 · Marchés de prédiction.** Simuler la calibration de probabilités sur des événements résolus, en respectant la source de règlement et l’horaire de diffusion. Mesurer les transactions non exécutées. Vérifier le cadre d’accès local avant toute autre étape.
- **Événements exceptionnels.** Les rachats partiels, les priorités aux petits porteurs et les créances décotées demandent un examen séparé des conditions publiées.

## Questions encore ouvertes

Quelles données continues peut-on obtenir et conserver ? Quelle durée de calcul la machine supporte-t-il sans interruption ? Combien d’événements indépendants subsistent après chaque filtre ? Quel montant en euros reste-t-il une fois les coûts fixes inclus ? Les réponses conditionnent le choix du prochain lot.
