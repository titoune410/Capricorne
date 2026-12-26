# Bilan — bots de trading memecoins (Kiwi, puis Capricorne)

Version 2, mise à jour le dimanche 20 décembre 2026. La version 1 s'arrêtait au 16/11 à 21 h 30 ; les sections ajoutées ou modifiées depuis sont marquées **(v2)**. Aucun argent réel n'a été engagé à aucun moment.

## En bref (v2)

En sept tests menés sur des données réelles, nous n'avons trouvé **aucune stratégie memecoins Solana rentable** pour nous, ni en copiant des traders, ni en appliquant des règles automatiques. Les résultats sont cohérents entre eux : la copie perd déjà avant frais, et les frais (environ 4,5 % par aller-retour sur Pump.fun) achèvent le reste.

- **Kiwi (« Survivants filtrés »)** : 0 trade, même fictif. La machine de Grok Bot dormait plus de 99 % du temps et l'entonnoir ne laissait rien passer.
- **Capricorne Copy** : dispositif fiable, insensible aux gels. Backtest sur 30 jours négatif (−161 $ sur 25 portefeuilles simulés avec 100 $ chacun).
- **Listes AlxCooks, 4 profils Pump.fun, portefeuille AlxCooks, chasse aux acheteurs précoces** : quatre pistes testées le 16/11, quatre résultats négatifs.
- **Suivi fictif en avant, groupe A (25 portefeuilles)** : −96,87 $ en frais hauts sur 45 trades au 17/11 au soir, soit environ −11 % par trade, comme le backtest.
- **Suivi fictif, groupe B (28 portefeuilles des chasses)** : 1 seul trade en une journée, condamné par construction.
- **Test S, méthode AlxCooks en règles automatiques** : perd à tous les délais d'exécution (−16 % par trade à 3 secondes), avec ou sans les signaux de tweets.
- **Limite commune à tous les tests** : un seul mois de données, pendant lequel SOL a perdu 31 %.
- **État au 20/12** — Les résultats de la sélection du 23/11 et du verdict du 07/12 restent inconnus (voir « Où en est-on »).

## Chronologie (v2)

| Date | Événement |
| --- | --- |
| 12/11 | Stratégie « Survivants filtrés » écrite, Kiwi mis en production à 18:15 en mode fictif |
| 12–14/11 | Kiwi éveillé 0,36 h sur 41,5 h, aucun trade |
| 14/11 | Kiwi mis en pause |
| 15–16/11 (nuit) | Conception de Capricorne Copy, premier backtest, démarrage du suivi fictif à 02:51 |
| 16/11 matin | Échec du relevé de 08:40, correction, réduction à 25 portefeuilles |
| 16/11 journée | Tests des listes AlxCooks, des 4 profils Pump.fun, du portefeuille AlxCooks, puis deux chasses avec Helius |
| 16/11 20:40 | Premier relevé réussi du groupe A : −30,77 $ en frais hauts (20 trades) |
| 16/11 21:31 | Lancement du groupe B (portefeuilles issus des chasses) |
| 16/11 23:18 | Analyse de la vidéo « transmission de savoir » d'AlxCooks, conception du test S |
| 17/11 nuit | Test S lancé en autonomie chez Capricorne ; rapport v1 terminé au matin |
| 17/11 11:30 | Demande de revérification du calcul des frais (filtre 0,2 SOL) |
| 17/11 soir | Test S v2 : verdict négatif confirmé. Relevé de 20:51 : groupe A −96,87 $, groupe B 1 trade |
| 17/11 soir | Recommandation : arrêter B, laisser A jusqu'au 23/11, puis clore la piste memecoins |
| 18/11 | Analyse d'un bot météo Kalshi vendu sur Gumroad (voir annexe) |
| 23/11 02:51 | Sélection du jour 7 du groupe A : **résultat non connu** |
| 07/12 | Verdict du jour 21 : **résultat non connu** |

## Bot n° 1 — Kiwi, « Survivants filtrés »

### Principe

Acheter seul des memecoins Solana âgés de 2 à 48 h, déjà sortis de Pump.fun, après dix filtres anti-arnaque, un score d'au moins 7 sur 10 (dont le sentiment sur X) et un droit de veto. Mises de 5 €, trois positions au plus, sorties automatiques.

### Fonctionnement prévu

Six agents en chaîne dans Grok Bot (Scout, Filtre, Analyste, Sceptique, Exécuteur, Journal), avec un scan toutes les 15 minutes.

### Résultat

- **0 trade**, capital fictif resté à 100,00 €.
- Le 12/11 : 78 tokens évalués, 4 ont passé les filtres, 2 sont allés en revue X, 2 vetos, aucun score ≥ 7.
- Machine éveillée 0,36 h sur 41,5 h, avec une nuit entière de veille (19:40 → 08:29).
- Un rapport du soir non envoyé faute de quota ; une mesure impossible (101 %).

### Pourquoi ça a échoué

1. **La machine de Grok Bot se met en veille** dès qu'aucun bot ne travaille. Les scripts de fond gèlent avec elle. Un scan toutes les 15 minutes est donc impossible.
2. **Entonnoir trop serré** : dix filtres, un score, un veto et une règle de repli cumulés.
3. **Mises trop petites** : 3 à 6 % de frais par aller-retour sur 5 €.
4. **Abonnement** : 30 $ par mois pèsent 30 % d'un capital de 100 €.

## Bot n° 2 — Capricorne Copy

### Principe

Mesurer honnêtement, en argent fictif, si copier des portefeuilles choisis est rentable après frais, glissement et retard. Un résultat négatif clairement établi compte comme un bon résultat.

### Comment il fonctionne

- **Reconstitution après coup.** L'historique de la blockchain est permanent : à chaque session, un script récupère les transactions des portefeuilles suivis depuis son dernier passage et simule les copies avec les prix d'époque. La machine peut dormir sans rien perdre.
- **Un script déterministe** (`capricorne.py`, dossier `capricorne/`) fait tout le calcul. L'IA ne fait que le lancer et résumer.
- **Routines** : 08:40 et 20:40 chaque jour, plus une réévaluation le dimanche à 18:40.
- **Robustesse** : état enregistré après chaque portefeuille, ordre tournant, arrêt propre à 12 minutes, reprise sur cache disque.
- **Données** : RPC public Solana, GeckoTerminal (bougies 1 minute), DexScreener (liquidité), et Helius (clé gratuite, lecture seule) depuis le 16/11.

### Règles de simulation (config « B », figée)

| Règle | Valeur |
| --- | --- |
| Capital fictif | 100 $ par portefeuille suivi |
| Ticket | 20 $ fixes, 3 positions ouvertes au plus, une par token |
| Achats copiés | premier achat du trader sur un token seulement |
| Achat ignoré si | achat du trader < 200 $ ; liquidité < 50 000 $ ; capitalisation < 300 000 $ ou > 20 M$ ; notre entrée > +10 % par rapport à la sienne ; prix absent |
| Entrée | ouverture de la bougie 1 minute suivante, +1,5 % de glissement |
| Frais | 1 % par ordre, plus frais de réseau en deux scénarios : 0,001 SOL (bas) et 0,005 SOL (hauts) par transaction |
| Sorties | miroir du trader ; stop à −25 % ; à +50 % vendre la moitié et remonter le stop au prix d'entrée ; à +150 % vendre la moitié du reste ; sortie totale après 72 h ; sortie pénalisée si la liquidité chute de moitié |
| Coupe-circuits | 4 pertes d'affilée : pause 24 h ; capital ≤ 60 $ : arrêt |

La config « A » (miroir seul, sans stop ni prise de profit) sert de comparaison dans les backtests.

### Sélection d'un portefeuille (§8)

Sur 30 jours de copie simulée : au moins 25 achats copiables et au plus 15 achats par jour ; détention médiane d'au moins 20 minutes ; résultat positif sur deux périodes distinctes ; résultat encore positif sans les 2 meilleurs trades.

### Critères de verdict (§10), fixés avant de voir les résultats

Au moins 30 trades simulés ; résultat net positif et supérieur à SOL simplement gardé ; perte maximale depuis un sommet de 25 % au plus ; résultat encore positif sans les 2 meilleurs trades. Le verdict se juge en « frais hauts », et se donne avec et sans l'abonnement. Sinon : pas d'argent réel.

### Suivi fictif en cours

- Démarré le 16/11 à 02:51 sur 53 portefeuilles, réduit à 25 après l'échec du relevé de 08:40 : 13 candidats « non célèbres » et les 12 moins mauvais des classements.
- **Jour 7 (23/11 à 02:51)** : on retient au plus 3 portefeuilles ayant au moins 6 achats copiés, un résultat net positif en frais hauts, encore positif sans leur meilleur trade. Si personne ne passe : pas d'argent réel.
- **Jour 21 (07/12)** : verdict sur les seuls retenus.

### Suivi fictif en avant : relevés (v2)

Le principe : ce sont les trades **futurs**, inconnus au moment du choix, qui tranchent. C'est le seul test qui ne souffre pas du biais des backtests.

**Groupe A (25 portefeuilles, départ 16/11 à 02:51)**

| Relevé | Trades copiés | Net frais hauts | Net frais bas | 100 $ gardés en SOL | Couverture des prix |
| --- | --- | --- | --- | --- | --- |
| 16/11, 20:40 | 20 | −30,77 $ | −10,19 $ | 99,82 $ | 92,1 % |
| 17/11, 08:40 | 26 | −44,61 $ | −17,44 $ | +0,6 % | 90,9 % |
| 17/11, 20:51 | 45 | **−96,87 $** | −48,50 $ | 100,64 $* | 90,9 % |

\* Repère SOL calculé à tort au 16/11 à 12:41, et non à l'heure du relevé.

Détail du relevé du 17/11 au soir :
- Sorties : 38 en suivant la vente du trader, 3 par le stop à −25 %, 1 par le stop d'entrée.
- 111 achats sautés : 49 parce que l'achat du trader faisait moins de 200 $, 30 faute de liquidité connue, 17 pour liquidité sous 50 000 $, 15 bloqués par le coupe-circuit après 4 pertes.
- Défauts techniques : un portefeuille bloqué au 16/11 à 12:41 (plus de 30 h de retard), et `2EGYsX` arrêté faute de transactions.
- **Lecture** : environ −11 % par trade, exactement comme le backtest. Débit correct (plus de 20 trades par jour), mais perte qui s'accélère.

**Groupe B (28 portefeuilles, départ 16/11 à 21:31:59)**

- Portefeuilles : les 44 présents sur 2 tokens de la chasse élargie et les 5 positifs de la première chasse, puis exclusion des robots, créateurs, premiers acheteurs récurrents et doublons : **28 retenus**.
- Mêmes règles de simulation que le groupe A, aucun assouplissement. Sélection prévue le 23/11 à 21:31.
- Au 17/11 au soir : **1 seul trade copié**, coupé par le stop à −25 %. Net −6,37 $ en frais hauts (−5,86 $ en frais bas), contre 101,26 $ pour 100 $ gardés en SOL.
- 31 achats sur 36 écartés parce que le trader misait moins de 200 $ ; 4 pour liquidité sous 50 000 $. Couverture 77,1 %, sous le seuil de 80 %.
- **Lecture** : à 0,6 trade copié par jour pour 28 portefeuilles, aucun ne pouvait atteindre les 6 achats exigés au jour 7. Verdict NO-GO faute de trades, par construction. Changer la règle des 200 $ en cours de route aurait faussé le test.

## Résultats des tests

### Test 1 — Backtest des classements (30 jours)

113 candidats collectés (79 kolscan, 34 GeckoTerminal). 73 écartés car trop actifs pour être lus, 40 exploitables, 25 simulés.

| Étape | Résultat cumulé |
| --- | --- |
| Brut : prix du trader, sans frais ni retard | −54,77 $ |
| Avec retard et glissement | −79,67 $ |
| Config B, frais hauts | −160,95 $ (57 trades, 10,5 % de gagnants) |
| Config A, frais hauts | −206,90 $ |
| 100 $ gardés en SOL | 69,03 $ |

- Aucun portefeuille ne passe le §8 ; le meilleur a 13 achats copiés.
- Débit : 1,93 trade copié par jour sur l'ensemble des 25.
- Couverture des prix : 50,5 % des achats éligibles. Les achats sans liquidité connue sont exclus, jamais estimés.
- **Assouplir aggrave** : achat minimum à 50 $ : −160,62 $ ; tous les achats copiés : −291,07 $ (84 trades) ; les deux : −302,49 $ (100 trades).

### Test 2 — Listes de suivi AlxCooks

Deux listes Solana de 1 282 et 775 portefeuilles, 1 898 différents, 159 en commun. Ce sont des listes de surveillance : célébrités, créateurs, snipers, robots.

Sur les 159 communs : 100 trop actifs, 12 inactifs, 41 à moins de 5 achats par semaine. **6 testables.**

| Mesure (6 portefeuilles, 30 jours) | Résultat |
| --- | --- |
| Tous leurs trades, sans aucun filtre | −57 112 $, soit −12,9 % des 443 334 $ achetés |
| Du meilleur au pire | −2,6 % à −21,2 % : les 6 perdent |
| Nos filtres, sans frais ni retard | +7,33 $ (12 trades) |
| Avec retard | −10,93 $ |
| Net frais hauts | −29,62 $ |

Limite : les 100 « trop actifs » n'ont pas été revérifiés.

### Test 3 — Quatre profils Pump.fun

| Portefeuille | Activité | Résultat affiché | Sans le meilleur token | Copie, net frais hauts |
| --- | --- | --- | --- | --- |
| cupsey `6DQAGJT7…bQqqP` | illisible : 99,5 à 100 % de transactions échouées | — | — | — |
| `9tH2zRYd…KpamAp` | 7,1 achats/jour | +1 344 169 $, presque entièrement latent | −1 829 $ | −15,08 $ (3 trades) |
| `2EJPiGHW…2HDpht` | 1,5 achat/jour | +418 374 $, dont 7 569 $ encaissés | −3 083 $ | +2,36 $ (1 trade) |
| `td8aZHWe…Q1Kpy` | 4 achats en 30 jours | +783 $, latent | environ 0 | −6,49 $ (1 trade) |

- `9tH2z…` a **créé** le token « ni hao cat » (mihao) et en a acheté 15,4 % à la création. Ses jetons « valent » 1,35 M$ pour un pool de 432 000 $ : gain en grande partie fictif.
- `2EJPi…` a acheté mihao cinq jours après la création ; tout son gain en vient.
- L'attribution des noms (M7Eiji, faceofsol, bronbroncore) aux trois dernières adresses n'est pas établie.

### Test 4 — Portefeuille public d'AlxCooks

| Mesure (30 jours) | Valeur |
| --- | --- |
| Achats | 4 023, soit 134 par jour ; plus de 30 000 transactions échouées |
| Détention médiane | environ 16 secondes |
| Résultat global | +7 550 $, dont 2 729 $ encaissés |
| Sans le meilleur token | −1 207 $ |
| Achats sur la courbe Pump.fun | 90 % |
| Trades copiables | 1 seul (+2,7 $ en frais hauts) |

- Premier acheteur sur 5 tokens ; 58 216 $ de jetons reçus par transfert puis revendus (exclus du calcul, origine inconnue).
- « Robot » est une étiquette de nos règles. Il peut s'agir d'un humain très outillé (terminal avec achat en un clic et ventes automatiques), ou d'un portefeuille différent de celui de ses lives. Non vérifié.
- Son serveur indique lui-même ne pas recommander le copy trading.

### Test 5 — Chasse aux acheteurs précoces de tokens gagnants

Méthode : partir de tokens qui ont réussi et duré, lister ceux qui les ont achetés entre 1 h et 48 h après le lancement (créateurs, initiés et robots exclus), garder ceux qui reviennent sur plusieurs tokens, puis les juger uniquement sur leurs autres trades.

**Première chasse (4 tokens : BLOB, RAMBO, JOB, FLOAT)**

- 2 378 acheteurs précoces ; aucun sur 3 tokens ; 13 sur 2, dont 2 robots.
- Sur les 11 restants, hors échantillon : 8 positifs en brut, 5 encore positifs sans leur meilleur token.
- En copie nette frais hauts, 4 positifs sur 1 à 3 trades chacun : `F5rdKV` +53,3 $, `HQ9wUm` +54,4 $, `oNuaeU` +35,0 $, `2s7h4n` +10,3 $. Trop peu de trades pour conclure.
- Signalements : un créateur de 6 tokens, un premier acheteur récurrent, deux portefeuilles probablement liés.

**Chasse élargie (15 tokens, 7 à 60 jours)**

| | Sur 2 tokens | Sur 3 tokens ou plus |
| --- | --- | --- |
| Attendu par pur hasard | environ 85 | environ 1,2 |
| Observé | 44 | 0 |

3 307 acheteurs précoces, aucun récurrent. La récurrence observée est **inférieure** au hasard : dans la fenêtre copiable, tomber sur un token gagnant ressemble à de la chance.

### Test 6 — Groupe B en suivi fictif (v2)

Voir « Suivi fictif en avant : relevés ». Les meilleurs candidats des chasses ne tradent presque jamais au-dessus de nos seuils : impossible à évaluer, donc impossible à copier.

### Test 7 — « Test S » : la méthode AlxCooks en règles automatiques (v2)

**Origine.** Une vidéo YouTube d'AlxCooks (« transmission de savoir ») montre qu'il ne fait pas de copy trading mais du **sniping** de nouveaux tokens Pump.fun : surveillance continue, décision en moins d'une minute, traqueur de tweets, achat très bas (5 000 à 10 000 $ de capitalisation), coupure rapide, suivi de la « méta ». Ses règles chiffrées :
- filtre anti-arnaque : au moins 0,2 SOL de frais payés sur le token avant migration (2 SOL après) ;
- méfiance si la majorité des détenteurs sont des portefeuilles neufs, regarder l'historique du créateur ;
- reprendre sa mise à +50 %, puis vendre par tranches de 10 à 25 % ;
- pas moins de 0,1 SOL par trade.

À lire avec recul : il gagne des commissions d'affiliation sur le volume de ses spectateurs, il est lui-même traqué (son achat passe avant le leur), il dit avoir tout reperdu après 2021 et que les débutants perdront « sûrement » leurs premiers SOL, et ses « 3 000 à 10 000 $ par jour » ne collent pas avec le portefeuille mesuré (+7 550 $ sur un mois, peut-être partiel).

**Question posée.** Ses règles mécaniques suffisent-elles à gagner, ou tout repose-t-il sur son jugement ?

**Protocole, fixé avant de voir les chiffres :**
- Échantillon : **9 188 tokens** lancés pendant 6 heures tirées au hasard entre le 3 et le 13/11, **tous** les tokens et pas seulement les gagnants.
- Règle de base R0 : achat quand un token atteint 7 500 $ de capitalisation en moins d'une heure avec au moins 0,2 SOL de frais payés ; sorties de la vidéo (mise reprise à +50 %, tranches, stop −25 %) et sortie au bout d'un temps limite T.
- Signaux ajoutés un par un : tweet rattaché, fraîcheur du tweet, premier token contre copies, taille du compte auteur, achat par un portefeuille des listes AlxCooks, historique du créateur (S6), portefeuilles neufs (S7). Plus le « jeu sur tweet » : achat immédiat du premier token après le tweet d'un gros compte.
- **Quatre délais d'exécution** : 1, 3, 30 et 120 secondes, pour savoir quel outil serait nécessaire (clic manuel, automatisme de plateforme type GMGN/Axiom/Trojan, petit serveur dédié).
- Mise de 0,1 SOL, frais réalistes, effet de notre propre achat sur le prix.
- Un groupe témoin sans filtre ; deux jours de données gardés de côté pour une validation unique.
- Seules les données connues au lancement sont utilisées (pas les vues ni les « j'aime » d'un tweet, gonflés après coup).

**Résultats, v1 (17/11 au matin)**

- 96 % des tokens sont revenus à leur point de départ. Sur les 980 qui ont atteint 7 500 $ dans l'heure, 30 % ont ensuite perdu 90 % ou plus.
- **Pump.fun prend 1,25 % par ordre**, en plus du ~1 % de la plateforme de trading : environ **4,5 % de frais par aller-retour**.

| Témoin sans filtre (609 trades) | Gagnants | Net frais hauts | Sans les 3 meilleurs |
| --- | --- | --- | --- |
| 3 s | 24 % | −10,2 SOL | −11,3 SOL |
| 30 s | 18 % | −7,5 SOL | −10,0 SOL |
| 120 s | 11 % | −3,2 SOL | −9,9 SOL |

- Meilleure variante en validation : +0,005 SOL, et −4,05 SOL sans ses 3 meilleurs trades.
- Jeu sur tweet : 13 trades, 0 gagnant.
- Problème : seuls 27 tokens sur 9 188 passaient le filtre « 0,2 SOL de frais », donc R0 et les signaux n'étaient pas évaluables.

**Correction et résultats, v2 (17/11 au soir)**

- La première mesure des frais oubliait la commission Pump.fun, qui fait **93,7 %** des frais d'un token (priorité 5,9 %, pourboires Jito 0,3 %, frais de base 0,1 %). Le filtre « 0,2 SOL de frais » revient donc surtout à exiger un minimum de volume échangé.
- Hypothèse retenue : 50 % de la commission théorique de 1,25 % du volume (proche de la médiane réelle, une partie des échanges passant par des routes sans commission). 131 tokens sur 609 passent au réglage (contre 7 avant), 116 sur 371 en validation.
- **R0 à 3 s, frais hauts, T = 5 min : −2,06 SOL sur 131 trades, soit −16 % par trade** ; −2,36 SOL sans ses 3 meilleurs trades. Une fois les ~4,5 % de frais retirés, il reste environ −11 % par trade dus aux tokens eux-mêmes : acheter à 7 500 $ après un premier pic de volume, c'est en moyenne acheter près du sommet.
- Aucun signal ne rend R0 positif sur assez de trades (S7 : +0,06 SOL sur 6 trades seulement ; S6 manquant).
- Validation, regardée une seule fois : les 3 combinaisons figées font −0,35, −0,62 et −0,64 SOL à 3 s, sur 20 à 35 trades. **Aucune combinaison retenue, à aucun délai.**
- Coût : 313 010 crédits Helius sur 350 000 prévus pour la v1 ; 0 crédit pour la v2 (RPC public).
- Limites : commission estimée et non mesurée token par token ; version à 100 % de commission (230 tokens) non rejouée ; S6 manquant ; GMGN illisible automatiquement (Cloudflare, erreur 403), donc pas de comparaison avec sa colonne « Total Fees » ; jours de validation déjà utilisés une fois pour le témoin. Aucune de ces limites ne peut raisonnablement effacer −16 % par trade.

**Conclusion.** Réduite à des règles automatiques, la méthode perd à tous les délais. Ce qui rapporterait éventuellement chez AlxCooks (jugement en quelques secondes, lecture de la « méta », vitesse, avance sur ses propres spectateurs) n'est pas reproductible par un bot.

## Ce qu'on a appris

### Sur le marché

1. **Les gros gains visibles ne sont pas copiables.** Ils viennent de la création du token, d'un achat dans le premier bloc, de jetons reçus gratuitement ou d'un robot.
2. **Hors de leur meilleur token, presque tous les traders testés perdaient.**
3. **Les montants des profils sont souvent des gains sur le papier**, parfois supérieurs à la liquidité disponible pour vendre.
4. **Plus un trader est suivi, moins il est copiable** : d'autres achètent avant vous.
5. **Les classements et listes populaires sont un mauvais vivier.**
6. **Les frais transforment un léger gain en perte** sur de petits tickets : 1 % par ordre, plus les frais de réseau.
7. **Le capital n'est pas le problème principal.** La copie perdait déjà avant frais.
8. **(v2) 96 % des tokens Pump.fun reviennent à zéro**, et ceux qui démarrent fort perdent souvent 90 % ensuite. Sur ces tokens, la plateforme, le créateur et les robots prélèvent leur part à chaque échange : le joueur moyen perd forcément.
9. **(v2) La vitesse ne crée pas l'avantage**, elle permet seulement d'exploiter un signal qui existe. Le test S n'a trouvé de signal à aucun délai, même à 1 ou 3 secondes.
10. **(v2) Les astuces qui arrivent jusqu'au particulier sont déjà exploitées.** Les snipers de Pump.fun sont les « SOES bandits » d'aujourd'hui ; les dark pools ne sont pas accessibles, et les « signaux » vendus à partir de leurs données valent peu. Ceux qui vendent formations, signaux ou bots gagnent souvent surtout grâce à la vente.

### Sur la méthode

1. **Tester en fictif avant tout argent réel**, avec des critères de verdict écrits à l'avance.
2. **Classer sur ce qu'un copieur aurait gagné**, jamais sur le résultat affiché du trader.
3. **Toujours retirer le meilleur token** pour voir ce qui reste.
4. **Séparer gains encaissés et gains latents.**
5. **Juger hors échantillon** : un trader choisi parce qu'il a acheté des gagnants aura forcément l'air bon sur ces gagnants.
6. **Comparer au hasard** avant de parler de talent.
7. **Ne jamais combler un trou de données par une estimation** ; publier le taux de couverture.
8. **Un backtest sur des gagnants récents est biaisé vers le haut.** Seul un suivi en avant tranche.
9. **(v2) Tester plusieurs délais d'exécution** : une stratégie rentable seulement dans la première seconde se joue contre des professionnels.
10. **(v2) Garder des jours de données de côté** et ne les regarder qu'une fois, sinon une des vingt variantes testées brillera par chance.
11. **(v2) Toujours un groupe témoin** (même sorties, sans filtre ou au hasard) pour savoir ce qu'apportent vraiment les filtres.
12. **(v2) Ne jamais changer une règle en cours de test**, même quand le test semble mal parti (cas du groupe B).
13. **(v2) Se méfier de l'idée de « dernière chance »** : c'est le moment où l'on assouplit un critère et où l'on croit un résultat dû au hasard.
14. **(v2) Vérifier que deux outils mesurent la même chose** avant de comparer un chiffre (cas des « frais payés » de GMGN).

### Sur les outils

| Outil | Ce qu'il faut savoir |
| --- | --- |
| Grok Bot | La machine dort dès qu'aucun bot ne travaille ; une commande au premier plan la tient éveillée environ 30 minutes ; les routines la réveillent. |
| Helius | Offre gratuite : 1 million de crédits par mois, 10 requêtes par seconde. Indispensable pour lire les portefeuilles très actifs. |
| RPC public Solana, GeckoTerminal | Gratuits mais limités : des centaines de refus pour excès de débit. |
| fomo | Ne copie pas automatiquement. Frais de 0,5 % avec un minimum d'environ 0,95 $ par ordre, lourd sur de petits tickets. |
| CopyFomo | Copie les traders fomo ; tarif non publié, produit récent sans audit. |
| GMGN, Trojan, Dawn | Copie par adresse de portefeuille ; environ 1 % par ordre (minimum 0,35 $ chez Dawn). Options pour un éventuel passage en réel. |
| Pump.fun (v2) | Commission de 1,25 % par ordre, qui représente ~94 % des frais d'un token. Avec la plateforme de trading, ~4,5 % par aller-retour. |
| GMGN (v2) | Page et API publique bloquées par Cloudflare (erreur 403) pour un script : pas de lecture automatique. |
| Fiches du bot « Rick » (Discord) (v2) | Titre : capitalisation et variation 1 h ; FDV et plus haut depuis l'appel ; Liq et ratio capitalisation/liquidité ; TH : parts des 5 plus gros détenteurs ; Fresh 1D/7D : part de portefeuilles neufs (signal d'alerte) ; PVP : imitations du même nom. |
| Automatismes rapides (v2) | GMGN, Axiom, Trojan : achat automatique sur filtre ou sur achat d'un portefeuille suivi en 1 à 5 s, ~1 % par ordre. Petit serveur branché sur un flux temps réel : ~1 s, quelques euros par mois. Grok Bot : plusieurs minutes. |
| Contrôle par Claude | L'accès à l'app Grok Bot expire après 30 minutes sans activité et doit être réapprouvé. Capricorne répond mieux à des questions chiffrées précises qu'à une demande générale. |

## Erreurs commises, à ne pas refaire

- Concevoir un bot qui suppose une machine allumée en continu sans le vérifier.
- Empiler des filtres sans mesurer combien de trades ils laissent passer.
- Sous-estimer les frais de réseau (0,05 $ supposés au départ, bien plus en réalité).
- Oublier le coût de l'abonnement dans le verdict.
- Prendre des comptes célèbres comme candidats.
- Fixer un cahier des charges trop large pour des sources de données gratuites.
- Lire un solde de profil comme une performance.
- (v2) Lancer un suivi (groupe B) sans estimer d'avance combien de trades il produira face aux critères de sélection.
- (v2) Mesurer un filtre (« frais payés ») sans vérifier ce que mesure l'outil d'origine.
- (v2) Confondre la limite d'un outil (Grok Bot réagit en minutes) avec une limite du projet.
- (v2) Écarter trop vite un signal difficile (les tweets) alors qu'une partie se teste objectivement.

## Pistes d'amélioration

### Sans changer de terrain

Recommandation du 17/11 (v2) : **clore la piste memecoins**. Sept tests négatifs et cohérents entre eux. Les pistes ci-dessous ne valent que si un jour le marché change franchement (marché haussier).

1. ~~Laisser finir le suivi fictif jusqu'au 23/11~~ : fait côté Capricorne en principe, résultat non connu.
2. ~~Entrée souple, verdict strict (groupe B)~~ : lancé le 16/11, condamné faute de trades.
3. **Refaire les mêmes tests dans un marché haussier.** L'outillage est prêt ; seul le mois de données change.
4. **Élargir la chasse** : plus de tokens, sur 3 à 6 mois, pour une comparaison au hasard plus solide.
5. **Assouplir le seuil de 25 trades** pour ne pas éliminer d'office les traders lents, en exigeant alors une période d'observation plus longue.
6. **Vérifier le portefeuille de live d'AlxCooks** : noter un achat montré en direct (token, heure à la minute) et le chercher dans l'historique.
7. **Filtre « météo du marché »** : ne rien ouvrir quand SOL est sous sa moyenne 20 jours. Sur le mois testé, il n'aurait ouvert aucune position.
8. **(v2) Rejouer le test S** dans un marché haussier, avec la commission à 100 % et le signal créateur (S6). Le script et le protocole existent chez Capricorne.
9. **(v2) Tester le jugement humain en direct** plutôt qu'en backtest : noter des tokens au moment de leur sortie (sessions de 30 minutes), puis regarder ce qu'ils sont devenus. Seul moyen honnête d'évaluer la « méta » et l'intuition.

### En changeant de terrain

| Terrain | Intérêt | Difficulté |
| --- | --- | --- |
| Contrats à terme crypto (BTC, ETH, SOL), par exemple sur Hyperliquid | Marchés liquides, historiques publics, retard sans importance | Effet de levier : risque de tout perdre en une journée |
| Marchés de prédiction (Polymarket) | Positions longues, avantage d'information plutôt que de vitesse | Marchés peu profonds ; accès à vérifier pour la France |
| Actions et ETF sur courtier régulé | Cadre réglementé, frais faibles | Rendements modestes |

Rappel : dans une étude sur la copie crypto en plateforme, 97 % des traders copiés étaient rentables contre 48 % de leurs copieurs. L'achat régulier d'un indice large reste le seul domaine où la majorité des participants gagne sur la durée.

## Où en est-on (v2, 20/12)

- **Dernier message de Capricorne reçu** : relevé du 17/11 au soir (ci-dessus).
- **Résultats inconnus** : la sélection du jour 7 (23/11) et le verdict du jour 21 (07/12). Au vu du rythme de perte du groupe A (−11 % par trade) et des critères (résultat positif en frais hauts, encore positif sans le meilleur trade), il est très probable qu'aucun portefeuille ne soit passé. C'est une estimation, pas un résultat.

## Annexe (v2) — Autres pistes étudiées à côté de Capricorne

Ces pistes viennent de nos autres discussions du projet (15 au 18/11). Rien n'y a été testé en réel ; les chiffres sont des estimations de l'époque, à revérifier avant d'agir.

### La grille de lecture : d'où vient le gain ?

| Famille | D'où vient le gain | Exemples | Gagner sans être le meilleur ? |
| --- | --- | --- | --- |
| Somme positive | Valeur créée | ETF actions (PEA), prêts, location, vendre un produit, compétences | Oui |
| Subventionné | Budget marketing de quelqu'un | Bonus de bookmakers, primes bancaires, primes Polymarket | Oui, mais limité et ponctuel |
| Somme nulle ou négative | Perte d'un autre joueur, moins les frais | Memecoins, paris sans avantage, trading court terme | Non |

Règle pratique : dans un jeu à somme nulle, celui qui gagne est « la maison » (plateforme, teneur de marché, prêteur). Nos bots memecoins jouaient côté joueur. Et une méthode n'est jamais à la fois peu connue, très rentable et passive : deux sur trois au mieux.

### Matched betting (bookmakers français)

- Principe : parier l'issue A chez le bookmaker qui offre le bonus et l'issue B chez un autre, pour transformer le bonus en gain quasi certain.
- Gain proportionnel à la mise **jusqu'au plafond du bonus** seulement ; mise optimale = plafond de l'offre.
- **Une fois par bookmaker** : c'est un capital de départ, pas un revenu. Total réaliste **300 à 400 €** (seuls Winamax et PMU Play remboursent en cash ; les paris gratuits valent 60 à 70 % de leur montant).
- Document de stratégie : « Stratégie matched betting — bookmakers français » (artifact Claude, treize offres classées, tableau de suivi).
- Les comptes Betclic à ~500 paris par jour avec des mises de 0,12 € ou 0,48 € sont probablement des comptes **limités** par le bookmaker : 5 à 7 € par jour au mieux.

### Polymarket

- Frais seulement pour les ordres au marché (catégorie × prix × (1 − prix)) ; les ordres limites sont gratuits.
- Sources de revenus : primes de liquidité (minimum 1 $ par jour), ristournes aux teneurs de marché, primes de détention (~4 % par an sur certains marchés).
- Rendement estimé : **3 à 10 % par an**, avec risque de perte sur la partie bot. Avec 100 €, le seuil de 1 $ par jour rend les primes de liquidité quasi inaccessibles ; intéressant seulement à partir de plusieurs milliers d'euros.
- Copy trading sur Polymarket : pire qu'ailleurs (retard, gains concentrés sur moins de 1 % des portefeuilles, positions couvertes ailleurs, initiés).
- Accès et légalité depuis la France : à vérifier, risque pénal évoqué.

### Bot météo Kalshi (18/11)

- Post Gumroad à 67 $ : modèle d'ensemble météo à 31 membres (GEFS via Open-Meteo) comparé aux prix Kalshi, « 410 % en une semaine ».
- Idée de fond saine, mais : 410 % sur une semaine = bruit ; ensembles bruts mal calibrés (23/31 ≠ 74 %) ; règlement sur une station précise du NWS ; données gratuites donc déjà exploitées ; carnets minces. Si l'avantage était réel, il ne serait pas vendu 67 $.
- Si un jour on s'y intéresse : reconstruire gratuitement (Open-Meteo ensemble + API Kalshi), paper trading sur plusieurs mois, mesurer la calibration (score de Brier). Kalshi est surtout réservé aux résidents américains.

### Argent « qui attend déjà » (sans risque, une seule fois)

- Primes d'ouverture de compte bancaire : Monabanq jusqu'à 280 €, BoursoBank 130 €, N26 100 € ; l'offre Fortuneo (260 €, code FTN1126) courait **jusqu'au 20/12/2026**. Lire les conditions (durée minimale de détention, cotisations). Estimation : 500 à 800 € en enchaînant les offres.
- **Ciclade** (comptes et assurances-vie oubliés, ciclade.fr, gratuit) : à faire **avant le 31/12/2026**, un projet de budget 2027 prévoyant un prélèvement de 17 % sur les sommes non réclamées (non voté au 15/11, à vérifier).
- Aides non demandées (prime d'activité, CSS) et indemnités de retard d'avion (250 à 600 €), à demander soi-même.

### Ce qui tient sur la durée

ETF actions mondiales dans un PEA (≈ 5 % par an au-dessus de l'inflation sur longue période, avec des baisses de 30 à 50 %), prêts et stablecoins prêtés (3 à 5 %), et surtout créer et vendre quelque chose ou augmenter ses compétences, seuls jeux sans plafond lié au capital.

## Sources

- [Docs CopyFomo](https://www.copyfomo.com/docs)
- [Revue CopyFOMO, defipill](https://defipill.xyz/telegram-trading-bots/copyfomo_review/)
- [Frais fomo, SolanaFloor](https://solanafloor.com/news/pump-fun-vs-fomo-gets-serious)
- [Étude Bitquery sur les classements de portefeuilles](https://cryptonews.net/news/market/33647991/)
- [Article arXiv sur la manipulation des copieurs](https://arxiv.org/html/2601.08641v2)
- [Rentabilité des traders Pump.fun, d'après CoinGecko](https://blog.bananagun.io/blog/can-you-make-money-trading-meme-coins)
- [Étude sur la copie crypto en plateforme](https://myfundedcapital.com/copy-trading-crypto/)
- [Forum : pauses de la machine Grok Bot](https://forum.cursor.com/t/grok-bot-bots-computer-paused-by-the-host-for-9-5-h-overnight-no-crash-inside-the-vm-plus-repeated-5-120-min-pauses/175562)
- [Offres Helius](https://helius.dev/docs/billing/plans)
- [Comparatif des outils de copie Solana](https://www.walletmaster.tools/blog/best-solana-copy-trading-tools/)
