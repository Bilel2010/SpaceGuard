# Jalon 07 — Injecter cinq anomalies

## Objectif pédagogique
Le simulateur connaît les perturbations appliquées, mais le détecteur n'utilise pas le label du scénario. Comparer les datagrammes reçus et les trames acceptées.

## Fichiers à ouvrir dans VS Code
spaceguard/channel.py, scenarios/catalogue.json

## Étapes
1. Lire le code concerné et identifier les entrées/sorties.
2. Exécuter la démonstration ci-dessous depuis la racine du projet.
3. Comparer le résultat aux critères d'acceptation.
4. Exécuter les tests du jalon (si prévus).
5. Reporter votre résultat dans docs/JOURNAL.md avant le jalon suivant.


```powershell
conda run --no-capture-output -n spaceguard-py311 python -u -m spaceguard.jalons 7
```


```powershell
conda run --no-capture-output -n spaceguard-py311 python -m pytest -v -s tests/test_07_channel.py
```
Alternative sans pytest : `conda run --no-capture-output -n spaceguard-py311 python -m unittest -v tests.test_07_channel`.

## Critères d'acceptation
Normal 10, perte 9, duplication 11, rejeu 11, altération 10, coupure 6 datagrammes reçus pour 10 émissions.

## Travail personnel
Explique avec tes mots le rôle de ce bloc, ses hypothèses, un exemple d'entrée et une sortie. Modifie un paramètre de simulation et vérifie les résultats sans casser les tests de référence.
