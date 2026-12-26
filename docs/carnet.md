# Veille trading et IA

**26 décembre 2026 · 16 fiches**

Les fiches 01 à 08 examinent huit publications publiques de sept auteurs. Les fiches 09 à 16 ajoutent des études, des données de marché et des outils de vérification.

**Premier test proposé.** Combiner les fiches 05, 09 et 11 pour mesurer si le financement aide à prévoir un rebond du bitcoin. Utiliser la fiche 10 si plusieurs variantes sont comparées.

Les gains annoncés sur X restent à vérifier. Chaque publication est identifiée par son numéro de post, même lorsqu’elle est partagée plusieurs fois.

## Comment décider si une idée mérite du temps

Avant le premier essai, écrire la règle, sa justification économique, le résultat de comparaison, les coûts et le critère d’abandon. Consigner chaque essai, y compris les échecs. Garder une période intacte pour la décision finale et simuler les ordres en temps réel avant d’envisager du capital réel.

## Recherche et validation

### 01 · Ryven — Séparer l’idée de son évaluation

[Article du 24 décembre · @imryven](https://x.com/imryven/status/2136170259040133551)

**Idée.** L’IA propose au plus trois hypothèses justifiées. Un programme séparé compte les essais, teste les règles et bloque l’accès à l’exécution. L’IA ne peut modifier ni les résultats, ni les limites de risque. Elle peut aussi ne rien proposer.

**Exemple publié.** Sur des prix aléatoires, l’auteur rapporte que la meilleure de 2 000 règles fait passer 10 000 $ fictifs à environ 27 000 $ en sept ans. Sur les trois années suivantes, le ratio de Sharpe médian annoncé tombe à −0,04. L’exemple illustre le risque de choisir un gagnant par hasard.

**Réserve.** Dans l’exemple de Ryven, chaque règle distincte peut consulter une fois les mêmes 30 % de données finales. Si ces résultats orientent les règles suivantes, la période perd son indépendance. Figer les candidats et les critères avant une seule évaluation finale du groupe. Après modification, attendre de nouvelles données.

**Test du système.** Vérifier qu’il sait écarter des signaux aléatoires et repérer un effet connu introduit volontairement dans des données simulées.

### 02 · Ryven — Huit outils à choisir selon le problème

[Publication du 25 décembre · @imryven](https://x.com/imryven/status/2136537150128624120)

| Outil | Usage envisagé | Limite à surveiller |
|---|---|---|
| [purgedcv](https://github.com/eslazarev/purged-cross-validation) | Éviter les chevauchements entre apprentissage et test, ajuster le Sharpe au nombre d’essais | Ne corrige pas une donnée future déjà incluse dans un signal |
| [MLflow](https://mlflow.org/docs/latest/ml/tracking/) | Conserver les paramètres et résultats de chaque expérience | Les variantes abandonnées doivent aussi être enregistrées |
| [FINSABER](https://github.com/waylonli/FINSABER) | Comparer des stratégies fondées sur une IA à des règles simples | Les [résultats sur actions](https://arxiv.org/abs/2505.07078) ne se généralisent pas automatiquement aux memecoins |
| [HftBacktest](https://github.com/nkaz001/hftbacktest) | Simuler la latence et la file d’attente dans un carnet d’ordres | [Le rejeu historique ne modélise pas l’impact de son propre ordre](https://hftbacktest.readthedocs.io/en/latest/order_fill.html) |
| [cvxportfolio](https://github.com/cvxgrp/cvxportfolio) | Répartir le capital sous contraintes de coûts et de risque | Dépend des hypothèses de coûts |
| [PyPortfolioOpt](https://github.com/PyPortfolio/PyPortfolioOpt) | Comparer plusieurs répartitions de portefeuille | Dépend de la qualité des estimations |
| [NautilusTrader](https://github.com/nautechsystems/nautilus_trader) | Réutiliser la logique de stratégie en simulation et en exécution | Les conditions d’exécution peuvent différer |
| [Freqtrade](https://github.com/freqtrade/freqtrade) | Simuler une stratégie crypto en temps réel | Vérifier le marché et la plateforme pris en charge |

**Priorité.** Commencer par un journal d’essais. Ajouter les outils en fonction du marché et de la question posée.

**Contrôle complémentaire.** La commande [lookahead-analysis de Freqtrade](https://www.freqtrade.io/en/latest/lookahead-analysis/) compare des simulations pour repérer les indicateurs qui utilisent des données futures. Vérifier que chaque type de signal a été déclenché. Un signal jamais observé échappe au contrôle.

### 03 · Roan — Organiser la recherche avec Claude

[Publication · @RohOnChain](https://x.com/rohonchain/status/2135396213910581658)

**Idée.** Séparer la recherche de signaux, leur traduction en règles, le test, la critique indépendante et le suivi en simulation.

**Test.** Introduire volontairement dans une stratégie fictive une donnée publiée après le signal. Vérifier que le contrôleur la refuse et ne peut pas modifier le test pour obtenir une validation.

### 04 · Khairallah — Adapter la stratégie aux conditions de marché

[Publication · @eng_khairallah1](https://x.com/eng_khairallah1/status/2135374551097745913)

**Idée.** Suivre plusieurs stratégies en simulation et varier leur poids selon la tendance et la volatilité observables au moment de la décision.

**Test.** Comparer une allocation fixe à une allocation adaptative, à risque comparable. Facturer les changements de position et le retard de détection. Écarter toute classification fondée sur ce qui s’est produit ensuite.

## Hypothèses et exécution

### 05 · Kodr — Rebond du bitcoin après une forte baisse

[Publication · @0xKodr](https://x.com/0xkodr/status/2133301191635550209)

**Hypothèse.** Après une chute horaire d’au moins 2 %, le BTC rebondit-il davantage si le dernier taux de financement publié dépassait le 90ᵉ percentile des 90 jours précédents ?

**Test.** Sur une seule plateforme, comparer ces baisses aux autres baisses admissibles. Ignorer les nouveaux signaux jusqu’à la sortie prévue. Simuler l’achat au premier prix vendeur disponible et la sortie quatre heures plus tard au prix acheteur. Déduire les frais. Sur un contrat perpétuel, intégrer le financement reçu ou payé. Dans la [variante au comptant](protocole.md), le taux sert uniquement d’indicateur. Publier les effectifs et l’incertitude sur l’écart de rendement.

### 06 · Naivy — Estimer un prix et simuler les ordres

[Publication · @Naiivy9](https://x.com/naiivy9/status/2132830840820277420)

**Idée.** Comparer une probabilité estimée au prix réellement proposé sur un marché de prédiction. Pour la tenue de marché, mesurer si les ordres sont surtout exécutés juste avant un mouvement défavorable.

**Test.** En simulation, enregistrer l’heure de l’information, le carnet disponible, la quantité échangeable, les ordres non exécutés et le prix après exécution. Les résultats des portefeuilles cités ne suffisent pas à reconstituer leur méthode.

### 07 · Venus — Mesurer la valeur ajoutée face au marché

[Publication · @RitOnchain](https://x.com/ritonchain/status/2136446892708077854)

**Idée.** Un bot peut gagner davantage qu’un indice simplement parce qu’il prend davantage de risque. Plusieurs stratégies peuvent aussi reproduire le même pari.

**Test.** Comparer les résultats nets à une exposition au marché de risque similaire. Mesurer la corrélation entre stratégies et les pertes simultanées pendant les baisses.

### 08 · Andrew Bramo — Mesurer ce qu’apporte le veto de Claude

[Publication · @itsbramo](https://x.com/itsbramo/status/2136484672708260274) · [PumpDesk](https://github.com/swcstudiospace/PumpDesk)

**Idée.** Grok repère des tokens Solana, un script applique des exclusions, puis Claude peut refuser les candidats restants.

**Réserves.** Le tutoriel simule des positions plafonnées à 50 $. Le récit promotionnel mentionne une position de 1 458 $ et une progression de 104 $ à 13 992 $ qui reste invérifiée. Le script exclut déjà BISKIT avant l’intervention de Claude. La grille de notation considère même un refus suivi d’une hausse de 40 % comme une bonne décision.

**Test.** Rejouer les mêmes candidats avec et sans veto de Claude. Garder les mêmes tailles, limites et sorties. Comparer les résultats nets des coûts, les pertes maximales et les occasions manquées. Ajouter un tirage aléatoire qui refuse autant de candidats que Claude pour mesurer si l’IA sélectionne mieux à exposition comparable.

## Ressources vérifiées et méthodes à tester

*Sélection du 26 décembre 2026 · Fiches 09 à 16*

Les liens renvoient aux articles, aux dépôts de code et à la documentation des fournisseurs. Ces ressources ont été examinées sur pièces. Les tests proposés ci-dessous restent à réaliser.

| Question | Fiches à utiliser |
|---|---|
| Le BTC rebondit-il après une forte baisse lorsque le financement est élevé ? | 05 pour la règle, 09 pour les prix, 10 pour les variantes, 11 pour le risque |
| Les portefeuilles Solana que l’on suit ont-ils un avantage reproductible ? | 12 pour les transactions et 13 pour le groupe de comparaison |
| Peut-on exploiter les déclarations publiques des dirigeants ? | 14 pour les données et le résultat contradictoire |
| Un signal sur actions tient-il après sa publication et à l’étranger ? | 15 pour les dates et 16 pour les pays |

### 09 · BTC — Reconstituer le prix d’entrée et de sortie

**Sources.** [Archives d’OKX Europe](https://www.okx.com/fr-fr/historical-data) · [Échantillons Tardis](https://docs.tardis.dev/downloadable-csv-files/overview) · [Exemples BTCUSDT](https://docs.tardis.dev/historical-data-details/binance-futures)

OKX indique proposer des historiques de financement des contrats perpétuels depuis mars 2022 et de profondeur du carnet d’ordres depuis mars 2023. Vérifier la couverture du contrat choisi, les droits d’accès et les éventuelles interruptions. Tardis permet de télécharger le premier jour de chaque mois sans clé pour tester la lecture des fichiers.

**Test pour la fiche 05.** Commencer par une journée. Reconstituer les meilleures offres de vente et d’achat, leur quantité et leur horodatage. Simuler une entrée après le délai de décision, une sortie quatre heures plus tard, puis soustraire les frais. Distinguer les prix au comptant des indicateurs du perpétuel sur la même plateforme. Comptabiliser le financement uniquement en cas de position simulée sur le perpétuel. Des premiers jours du mois isolés ne permettent pas d’évaluer la stratégie.

### 10 · arch — Vérifier si une variante bat vraiment la référence

**Sources.** [Dépôt Python de Kevin Sheppard](https://github.com/bashtage/arch) · [Profil à Oxford](https://www.economics.ox.ac.uk/people/kevin-sheppard) · [Méthode SPA de Hansen](https://arch.readthedocs.io/en/stable/multiple-comparison/multiple-comparison-reference.html) · [Exemples](https://arch.readthedocs.io/en/latest/multiple-comparison/multiple-comparison_examples.html)

Le test SPA compare une famille de variantes à une référence commune en tenant compte du fait qu’on en a essayé plusieurs. Il complète le journal d’essais de la fiche 02.

**Test.** Si plusieurs filtres de financement ont été essayés, inclure tous les essais. Comparer à l’achat après chaque baisse admissible, sans filtre. Sur un même calendrier, utiliser l’opposé des rendements nets comme pertes, comptabiliser les périodes sans position et imposer le même budget de risque. Documenter le choix de la longueur des blocs de rééchantillonnage et sa sensibilité.

**Limite.** Un résultat favorable au groupe ne désigne pas le gagnant. Pour identifier les variantes, la bibliothèque propose StepM. Garder une période finale intacte dans les deux cas.

### 11 · Bitcoin — Distinguer une prime élevée d’un signal de rebond

**Sources.** [Schmeling, Schrimpf et Todorov, document de travail 1087 de la Banque des règlements internationaux](https://www.bis.org/publications/working-paper-1087-crypto-carry) · [Ackerer, Hugonnier et Jermann sur les contrats perpétuels](https://www.nber.org/papers/w32936)

Dans l’étude de la BRI, une forte prime des contrats à terme par rapport au comptant précède davantage de chutes. Cette prime et le paiement périodique de financement d’un perpétuel sont deux mesures différentes. L’étude ne valide donc pas le rebond à quatre heures de la fiche 05.

**Test.** En plus du rendement moyen à quatre heures, comparer la pire baisse subie entre l’entrée et la sortie et la moyenne des 5 % de résultats les plus faibles. Publier le nombre d’événements dans chaque groupe. Si les observations extrêmes sont trop rares, laisser la question ouverte.

### 12 · Solana — Éviter de compter plusieurs fois le même achat

**Sources.** [Dune, échanges par étape](https://dune.com/docs/data-catalog/curated/dex-trades/solana/solana-dex-trades) · [Échanges agrégés par Jupiter](https://dune.com/docs/data-catalog/curated/dex-trades/solana/jupiter-aggregator-trades) · [Code SQL de Spellbook](https://github.com/duneanalytics/spellbook) · [Conditions d’accès](https://dune.com/pricing)

Sur Dune, `dex_solana.trades` détaille chaque passage dans une réserve de liquidité. Pour les échanges pris en charge par Jupiter, `jupiter_solana.aggregator_swaps` décrit l’opération de départ à l’arrivée. Un achat USDC → SOL → token peut donc produire deux lignes techniques pour une seule décision.

**Test.** Sur 20 transactions Jupiter, rapprocher identifiant de transaction, portefeuille, instructions et variations nettes de jetons. Contrôler les frais et les transactions qui contiennent plusieurs échanges. Éviter d’additionner les deux tables ou de réduire systématiquement toute transaction à une seule décision. Recalculer le classement des portefeuilles après rapprochement.

**Accès.** La consultation de tableaux publics est gratuite. Les requêtes personnalisées et les exports peuvent nécessiter un forfait. Le principe de rapprochement s’applique aussi à des données déjà collectées.

### 13 · Crypto — Comparer chaque portefeuille à des placements de risque similaire

**Sources.** [Liu, Tsyvinski et Wu, Journal of Finance, 2022, avec code de réplication en annexe](https://doi.org/10.1111/jofi.13119) · [Ammann, Burdorf, Liebi et Stöckl, Université de Saint-Gall](https://alexandria.unisg.ch/entities/publication/ed11eb12-4cd1-4e08-b3a4-f577ad6e4a66)

La première étude identifie trois facteurs de rendement des cryptos, à savoir le marché, la capitalisation et la tendance récente des prix. La seconde montre, sur 3 904 cryptos entre 2014 et 2021, que l’exclusion des actifs disparus peut fortement gonfler les résultats, particulièrement lorsque chaque actif reçoit le même poids.

**Test.** À chaque achat copié, constituer un panier de comparaison à la même date, de taille, liquidité et tendance similaires. Inclure les tokens disparus et les portefeuilles devenus inactifs. Signaler les sorties impossibles et tester une récupération nulle en scénario défavorable. Comparer les résultats nets après le délai de copie, avec et sans le meilleur trade.

**Limite.** Ce protocole adapte les articles aux memecoins Solana. Sa validité sur ce marché reste à établir.

### 14 · Actions américaines — Peut-on copier les achats de dirigeants ?

**Sources.** [Données trimestrielles de la SEC](https://www.sec.gov/data-research/sec-markets-data/insider-transactions-data-sets) · [Diffusion des dépôts EDGAR](https://www.sec.gov/search-filings/edgar-application-programming-interfaces) · [Notice du Form 4](https://www.sec.gov/file/form4pdf) · [EdgarTools de Dwight Gunning](https://github.com/dgunning/edgartools)

[Cohen, Malloy et Pomorski, Journal of Finance, 2012](https://doi.org/10.1111/j.1540-6261.2012.01740.x) distinguent les dirigeants dont les opérations suivent un calendrier régulier. Un critère de l’[annexe](https://afajof.org/wp-content/uploads/files/supplements/Decoding_Inside_Information-.pdf) est d’avoir effectué une transaction le même mois pendant trois années consécutives.

**Contre-épreuve.** [Oenschläger et Möllenhoff, Finance Research Letters, 2025, tableau 1](https://doi.org/10.1016/j.frl.2024.106514) étudient une stratégie de copie rapide. Sur 25 636 observations, l’achat au prix moyen pondéré par le volume des 30 premières minutes disponibles après publication, suivi d’une vente à la clôture du jour de bourse suivant celui de l’achat, donne un rendement ajusté du marché de **+0,33 % en moyenne et 0,00 % en médiane**, avant frais. Les gains sont sensibles à la liquidité. L’étude utilise un filtre différent de celui de 2012.

**Test.** Vérifier les formulaires d’origine sur un échantillon. Le code P peut inclure des achats privés. Distinguer les achats sur le marché, les opérations planifiées et les historiques trop courts pour classer un dirigeant. Comparer les achats réguliers et atypiques à montant fixe, au premier prix accessible après diffusion publique, avec frais et écart achat-vente. Exclure les prix antérieurs au dépôt.

### 15 · Open Source Asset Pricing — Vérifier si un signal survit à sa publication

**Sources.** [Andrew Y. Chen et Tom Zimmermann, Critical Finance Review, 2022](https://www.openassetpricing.com/) · [Données disponibles sans compte](https://www.openassetpricing.com/data/) · [Dépôt CrossSection](https://github.com/OpenSourceAP/CrossSection)

La publication d’octobre 2026 décrit 212 indicateurs. La plupart des séries vont jusqu’en décembre 2025. Les auteurs documentent les corrections entre versions. Recalculer toute la base à partir des données brutes peut nécessiter des abonnements.

**Test.** Choisir à l’avance un seul signal, par exemple la poursuite de la tendance des prix. Garder sa définition d’origine. Comparer la période étudiée, les années après publication et la période récente. Noter la version des données, la rotation du portefeuille et le niveau de frais qui annulerait le gain.

### 16 · Global Factor Data — Vérifier si l’effet existe aussi en France

**Sources.** [Jensen, Kelly et Pedersen, Journal of Finance, 2023](https://doi.org/10.1111/jofi.13249) · [Séries précalculées](https://jkpfactors.com/data) · [Documentation des pays](https://data.jkpfactors.com/documents/Documentation.pdf) · [Dépôt Python](https://github.com/bkelly-lab/jkp-data)

Les auteurs couvrent 153 caractéristiques regroupées en 13 thèmes dans 93 pays, dont la France. Leur dépôt requiert un abonnement WRDS pour reconstituer la base. Les rendements des portefeuilles déjà calculés sont disponibles séparément.

**Test.** Choisir les marchés avant de regarder les résultats. Comparer le même signal en France et aux États-Unis sur des dates communes, avec les mêmes conventions. S’il vient de la fiche 15, rapprocher les définitions et les pondérations. Les séries de facteurs en dollars combinent souvent achats et ventes à découvert. Pour juger la faisabilité sur un PEA, examiner séparément la partie acheteuse, les titres éligibles, les frais et l’effet de change.

## Pour les prochaines publications

Conserver le lien d’origine, l’auteur, la nouveauté, les éléments vérifiables, la principale réserve et le test qui permettrait de trancher. Si le lien existe déjà, compléter sa fiche uniquement lorsque de nouveaux éléments le justifient.
