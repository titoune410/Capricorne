# Bilan — bots de trading memecoins (Kiwi, puis Capricorne)

État au lundi 16 novembre 2026, 21 h 30 (heure de Paris). Aucun argent réel n'a été engagé à aucun moment.

## En bref

En cinq tests menés sur des données réelles, nous n'avons trouvé aucun trader de memecoins Solana rentable à copier avec un petit capital. Le problème principal n'est ni le réglage du bot ni le capital : les traders testés perdaient eux-mêmes hors de leur meilleur token, et les gains visibles viennent surtout de positions d'initié ou de robots, impossibles à suivre.

- **Kiwi (« Survivants filtrés »)** : 0 trade, même fictif. La machine de Grok Bot dormait plus de 99 % du temps et l'entonnoir ne laissait rien passer.
- **Capricorne Copy** : dispositif fiable, insensible aux gels. Backtest sur 30 jours négatif (−161 $ sur 25 portefeuilles simulés avec 100 $ chacun).
- **Listes AlxCooks, 4 profils Pump.fun, portefeuille AlxCooks, chasse aux acheteurs précoces** : quatre pistes testées le 16/11, quatre résultats négatifs.
- **En cours** : suivi fictif en avant sur 25 portefeuilles. Sélection le 23/11, verdict le 07/12.
- **Limite commune à tous les tests** : un seul mois de données, pendant lequel SOL a perdu 31 %.

## Chronologie

| Date | Événement |
| --- | --- |
| 12/11 | Stratégie « Survivants filtrés » écrite, Kiwi mis en production à 18:15 en mode fictif |
| 12–14/11 | Kiwi éveillé 0,36 h sur 41,5 h, aucun trade |
| 14/11 | Kiwi mis en pause |
| 15–16/11 (nuit) | Conception de Capricorne Copy, premier backtest, démarrage du suivi fictif à 02:51 |
| 16/11 matin | Échec du relevé de 08:40, correction, réduction à 25 portefeuilles |
| 16/11 journée | Tests des listes AlxCooks, des 4 profils Pump.fun, du portefeuille AlxCooks, puis deux chasses avec Helius |
| 23/11 02:51 | Sélection du jour 7 (à venir) |
| 07/12 | Verdict du jour 21 (à venir) |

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

## Ce qu'on a appris

### Sur le marché

1. **Les gros gains visibles ne sont pas copiables.** Ils viennent de la création du token, d'un achat dans le premier bloc, de jetons reçus gratuitement ou d'un robot.
2. **Hors de leur meilleur token, presque tous les traders testés perdaient.**
3. **Les montants des profils sont souvent des gains sur le papier**, parfois supérieurs à la liquidité disponible pour vendre.
4. **Plus un trader est suivi, moins il est copiable** : d'autres achètent avant vous.
5. **Les classements et listes populaires sont un mauvais vivier.**
6. **Les frais transforment un léger gain en perte** sur de petits tickets : 1 % par ordre, plus les frais de réseau.
7. **Le capital n'est pas le problème principal.** La copie perdait déjà avant frais.

### Sur la méthode

1. **Tester en fictif avant tout argent réel**, avec des critères de verdict écrits à l'avance.
2. **Classer sur ce qu'un copieur aurait gagné**, jamais sur le résultat affiché du trader.
3. **Toujours retirer le meilleur token** pour voir ce qui reste.
4. **Séparer gains encaissés et gains latents.**
5. **Juger hors échantillon** : un trader choisi parce qu'il a acheté des gagnants aura forcément l'air bon sur ces gagnants.
6. **Comparer au hasard** avant de parler de talent.
7. **Ne jamais combler un trou de données par une estimation** ; publier le taux de couverture.
8. **Un backtest sur des gagnants récents est biaisé vers le haut.** Seul un suivi en avant tranche.

### Sur les outils

| Outil | Ce qu'il faut savoir |
| --- | --- |
| Grok Bot | La machine dort dès qu'aucun bot ne travaille ; une commande au premier plan la tient éveillée environ 30 minutes ; les routines la réveillent. |
| Helius | Offre gratuite : 1 million de crédits par mois, 10 requêtes par seconde. Indispensable pour lire les portefeuilles très actifs. |
| RPC public Solana, GeckoTerminal | Gratuits mais limités : des centaines de refus pour excès de débit. |
| fomo | Ne copie pas automatiquement. Frais de 0,5 % avec un minimum d'environ 0,95 $ par ordre, lourd sur de petits tickets. |
| CopyFomo | Copie les traders fomo ; tarif non publié, produit récent sans audit. |
| GMGN, Trojan, Dawn | Copie par adresse de portefeuille ; environ 1 % par ordre (minimum 0,35 $ chez Dawn). Options pour un éventuel passage en réel. |
| Contrôle par Claude | L'accès à l'app Grok Bot expire après 30 minutes sans activité et doit être réapprouvé. Capricorne répond mieux à des questions chiffrées précises qu'à une demande générale. |

## Erreurs commises, à ne pas refaire

- Concevoir un bot qui suppose une machine allumée en continu sans le vérifier.
- Empiler des filtres sans mesurer combien de trades ils laissent passer.
- Sous-estimer les frais de réseau (0,05 $ supposés au départ, bien plus en réalité).
- Oublier le coût de l'abonnement dans le verdict.
- Prendre des comptes célèbres comme candidats.
- Fixer un cahier des charges trop large pour des sources de données gratuites.
- Lire un solde de profil comme une performance.

## Pistes d'amélioration

### Sans changer de terrain

1. **Laisser finir le suivi fictif** jusqu'au 23/11, sans rien modifier.
2. **Entrée souple, verdict strict** : ajouter au suivi fictif les 5 portefeuilles positifs de la première chasse et les 44 présents sur 2 tokens, et laisser les semaines suivantes trancher. Non lancé, en attente de décision.
3. **Refaire les mêmes tests dans un marché haussier.** L'outillage est prêt ; seul le mois de données change.
4. **Élargir la chasse** : plus de tokens, sur 3 à 6 mois, pour une comparaison au hasard plus solide.
5. **Assouplir le seuil de 25 trades** pour ne pas éliminer d'office les traders lents, en exigeant alors une période d'observation plus longue.
6. **Vérifier le portefeuille de live d'AlxCooks** : noter un achat montré en direct (token, heure à la minute) et le chercher dans l'historique.
7. **Filtre « météo du marché »** : ne rien ouvrir quand SOL est sous sa moyenne 20 jours. Sur le mois testé, il n'aurait ouvert aucune position.

### En changeant de terrain

| Terrain | Intérêt | Difficulté |
| --- | --- | --- |
| Contrats à terme crypto (BTC, ETH, SOL), par exemple sur Hyperliquid | Marchés liquides, historiques publics, retard sans importance | Effet de levier : risque de tout perdre en une journée |
| Marchés de prédiction (Polymarket) | Positions longues, avantage d'information plutôt que de vitesse | Marchés peu profonds ; accès à vérifier pour la France |
| Actions et ETF sur courtier régulé | Cadre réglementé, frais faibles | Rendements modestes |

Rappel : dans une étude sur la copie crypto en plateforme, 97 % des traders copiés étaient rentables contre 48 % de leurs copieurs. L'achat régulier d'un indice large reste le seul domaine où la majorité des participants gagne sur la durée.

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
