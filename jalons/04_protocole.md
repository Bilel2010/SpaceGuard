# Jalon 04 — Construire une trame structurée

## Objectif pédagogique
La télémétrie est un objet payload dans une enveloppe. Le compteur et la session identifient l'ordre des messages. La sérialisation canonique assure les mêmes octets pour un même body.

## Fichiers à ouvrir dans VS Code
spaceguard/protocol.py, docs/PROTOCOLE.md

## Étapes
1. Lire le code concerné et identifier les entrées/sorties.
2. Exécuter la démonstration ci-dessous depuis la racine du projet.
3. Comparer le résultat aux critères d'acceptation.
4. Exécuter les tests du jalon (si prévus).
5. Reporter votre résultat dans docs/JOURNAL.md avant le jalon suivant.


```powershell
conda run --no-capture-output -n spaceguard-py311 python -u -m spaceguard.jalons 4
```


```powershell
conda run --no-capture-output -n spaceguard-py311 python -m pytest -v -s tests/test_04_protocol.py
```
Alternative sans pytest : `conda run --no-capture-output -n spaceguard-py311 python -m unittest -v tests.test_04_protocol`.

## Critères d'acceptation
Lire le JSON affiché. Modifier le compteur : comprendre pourquoi 0 et les valeurs non entières sont refusés.

## Travail personnel
Explique avec tes mots le rôle de ce bloc, ses hypothèses, un exemple d'entrée et une sortie. Modifie un paramètre de simulation et vérifie les résultats sans casser les tests de référence.
