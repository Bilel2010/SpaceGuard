# Jalon 08 — Détecter et journaliser

## Objectif pédagogique
Le HMAC filtre les trames corrompues ; les séquences préviennent les répétitions ; le timeout signale l'absence de nouvelle trame valide. Le canal est supposé ordonné et sans rollover de compteur ; une ancienne séquence ne prouve pas une intention malveillante.

## Fichiers à ouvrir dans VS Code
spaceguard/detector.py, spaceguard/simulation.py

## Étapes
1. Lire le code concerné et identifier les entrées/sorties.
2. Exécuter la démonstration ci-dessous depuis la racine du projet.
3. Comparer le résultat aux critères d'acceptation.
4. Exécuter les tests du jalon (si prévus).
5. Reporter votre résultat dans docs/JOURNAL.md avant le jalon suivant.


```powershell
conda run --no-capture-output -n spaceguard-py311 python -u -m spaceguard.jalons 8
```


```powershell
conda run --no-capture-output -n spaceguard-py311 python -m pytest -v -s tests/test_08_detector.py
```
Alternative sans pytest : `conda run --no-capture-output -n spaceguard-py311 python -m unittest -v tests.test_08_detector`.

## Critères d'acceptation
Nominal : pas d'alerte ; GAP, DUPLICATE, OLD_SEQUENCE, BAD_HMAC et TIMEOUT apparaissent dans les scénarios correspondants ; RECOVERY lors de la reprise.

## Travail personnel
Explique avec tes mots le rôle de ce bloc, ses hypothèses, un exemple d'entrée et une sortie. Modifie un paramètre de simulation et vérifie les résultats sans casser les tests de référence.
