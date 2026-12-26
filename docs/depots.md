# Guide des dépôts GitHub

Les liens ci-dessous renvoient à des projets externes. Le choix dépend de la question à résoudre. Les identifiants S renvoient à [l’index des sources](sources.csv) et les numéros de fiches au [carnet](carnet.md).

## Comparer plusieurs hypothèses

| Dépôt | Usage à examiner | Limite ou question à vérifier |
|---|---|---|
| [arch](https://github.com/bashtage/arch) · S24 | Évaluer une famille de variantes face à une référence, avec les méthodes SPA et StepM | Un résultat favorable au groupe ne désigne pas à lui seul une règle précise. Fiche 10. |
| [purged-cross-validation](https://github.com/eslazarev/purged-cross-validation) · S03 | Séparer des périodes dont les fenêtres de résultat se chevauchent | Une information future déjà présente dans les données reste un problème. Fiche 02. |
| [FINSABER](https://github.com/waylonli/FINSABER) · S05 | Examiner comment comparer une approche fondée sur l’IA à des règles simples | Les résultats sur actions ne se transposent pas directement aux cryptomonnaies. Fiche 02. |

Pour conserver les expériences, la fiche 02 présente aussi la [documentation de MLflow](https://mlflow.org/docs/latest/ml/tracking/). La question essentielle est de pouvoir retrouver toutes les variantes, y compris les abandons.

## Examiner l’exécution et le risque

| Dépôt | Question qu’il pourrait aider à étudier |
|---|---|
| [HftBacktest](https://github.com/nkaz001/hftbacktest) · S07 | Quel effet auraient le délai et la position dans la file d’attente ? Le rejeu du passé ne restitue pas l’impact de son propre ordre. |
| [NautilusTrader](https://github.com/nautechsystems/nautilus_trader) · S11 | Comment représenter l’ordre des événements de marché et des décisions simulées ? |
| [Freqtrade](https://github.com/freqtrade/freqtrade) · S12 | Quels contrôles pourraient détecter l’utilisation d’informations futures dans une stratégie crypto ? Voir aussi S13. |
| [cvxportfolio](https://github.com/cvxgrp/cvxportfolio) · S09 et [PyPortfolioOpt](https://github.com/PyPortfolio/PyPortfolioOpt) · S10 | Comment comparer des répartitions de risque si plusieurs stratégies sont d’abord validées séparément ? Voir M2. |

## Retrouver les données et les études

| Dépôt | Utilité pour la recherche |
|---|---|
| [Spellbook](https://github.com/duneanalytics/spellbook) · S32 | Examiner la définition d’un échange sur Solana et comprendre quand plusieurs étapes représentent un seul achat. Fiche 12. |
| [EdgarTools](https://github.com/dgunning/edgartools) · S39 | Étudier les déclarations de dirigeants et les rapprocher des formulaires d’origine de la SEC. Fiche 14. |
| [CrossSection](https://github.com/OpenSourceAP/CrossSection) · S45 | Retrouver les définitions de signaux sur actions et leurs dates de publication. Fiche 15. |
| [jkp-data](https://github.com/bkelly-lab/jkp-data) · S49 | Étudier la comparaison entre pays. La reconstruction complète et les séries déjà calculées ont des conditions d’accès différentes. Fiche 16. |

## Comment juger un nouveau dépôt ?

Relever l’auteur, le lien vers la méthode, la licence, les données requises et les limites mentionnées. Vérifier si la comparaison inclut un témoin, les coûts et les décisions refusées. Une capture de gains reste une affirmation de l’auteur tant que les conditions de l’expérience ne sont pas reproductibles.

Pour un exemple de lecture critique, voir la fiche 08 sur [PumpDesk](https://github.com/swcstudiospace/PumpDesk). Les exclusions appliquées avant le passage de l’IA compliquent l’attribution des résultats à celle-ci.
