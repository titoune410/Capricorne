# Bilan méthodologique

## Comptes rendus de Kiwi et Capricorne Copy

| Version | Contenu |
|---|---|
| [16 novembre 2026 · V1](archives/Bilan%20bots%20copy%20trading.md) | Chronologie de Kiwi, règles de copie, seuils et tableaux des cinq premiers tests |
| [20 décembre 2026 · V2](archives/bilan-bots-copy-trading%20v2.md) | Reprise des cinq tests, relevés des groupes A et B, test S et correction du calcul des frais |

La V2 complète la V1. Les cinq premiers tests sont les mêmes dans les deux documents. Les montants des simulations et les performances affichées par les profils observés correspondent à deux mesures différentes. Les relevés des 23 novembre et 7 décembre restent inconnus dans la V2.

Ces archives restituent les observations et les hypothèses de l’époque. Les essais n’ont pas été rejoués pour cette publication. Les notes de gestion des outils ont été abrégées.

## Kiwi et la disponibilité

Une collecte censée fonctionner en permanence peut manquer presque toutes les observations si son hôte se met en veille. Un empilement de filtres peut ensuite éliminer tous les candidats restants. Sans opération observée, la rentabilité est inconnue. D’où la vérification des heures manquantes, une trace des refus et des tests de reprise.

## Capricorne et la copie de transactions

Les anciens essais sur les memecoins ont rencontré trois obstacles. Des profils sélectionnés après une forte hausse concentrent parfois leur performance sur une seule opération. Les prix accessibles après alerte diffèrent des prix initiaux. Enfin, la liquidité et les frais peuvent absorber un léger avantage brut.

Une étude séparée sur douze adresses a examiné l’accord entre plusieurs traders. Le résultat était sensible à un faible surcoût et au retrait des meilleurs gains. Les adresses avaient été choisies en fin de période, ce qui empêche d’y voir une validation indépendante.

## Conséquences pour la suite

1. Mesurer la couverture avant de calculer des rendements.
2. Comparer les règles à un témoin simple sur un calendrier commun.
3. Comptabiliser l’écart achat-vente, les frais, le délai et la taille réellement négociable.
4. Signaler les sorties difficiles et les positions incomplètes.
5. Conserver les échecs et séparer exploration et confirmation.

Ces observations motivent la conception du moteur. Leur portée est limitée aux anciens échantillons. Aucune campagne historique n’est certifiée par le présent dépôt.
