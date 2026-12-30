# Jalon 06 — Relier émetteur et station au sol

## Objectif pédagogique
Deux sockets UDP locales échangent le datagramme signé. Le système attribue un port libre ; aucune connexion extérieure. Les pertes sont injectées au niveau applicatif.

## Fichiers à ouvrir dans VS Code
spaceguard/transport.py

## Étapes
1. Lire le code concerné et identifier les entrées/sorties.
2. Exécuter la démonstration ci-dessous depuis la racine du projet.
3. Comparer le résultat aux critères d'acceptation.
4. Exécuter les tests du jalon (si prévus).
5. Reporter votre résultat dans docs/JOURNAL.md avant le jalon suivant.


```powershell
conda run --no-capture-output -n spaceguard-py311 python -u -m spaceguard.jalons 6
```


```powershell
conda run --no-capture-output -n spaceguard-py311 python -m pytest -v -s tests/test_06_transport.py
```
Alternative sans pytest : `conda run --no-capture-output -n spaceguard-py311 python -m unittest -v tests.test_06_transport`.

## Critères d'acceptation
La réception vérifie et affiche la température 26. Aucun service distant nécessaire.

## Travail personnel
Explique avec tes mots le rôle de ce bloc, ses hypothèses, un exemple d'entrée et une sortie. Modifie un paramètre de simulation et vérifie les résultats sans casser les tests de référence.
