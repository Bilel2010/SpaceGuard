# Jalon 03 — Générer la télémétrie EPS/TCS/ADCS

## Objectif pédagogique
Une orbite pédagogique se compose de 59 min de soleil et 36 min d'éclipse. EPS : 16 W au soleil, charges 8 W, batterie 16 Wh ; 4,8 Wh consommés en éclipse, soit 30 %. Température, tension et attitude sont des modèles illustratifs.

## Fichiers à ouvrir dans VS Code
spaceguard/satellite.py

## Étapes
1. Lire le code concerné et identifier les entrées/sorties.
2. Exécuter la démonstration ci-dessous depuis la racine du projet.
3. Comparer le résultat aux critères d'acceptation.
4. Exécuter les tests du jalon (si prévus).
5. Reporter votre résultat dans docs/JOURNAL.md avant le jalon suivant.


```powershell
conda run --no-capture-output -n spaceguard-py311 python -u -m spaceguard.jalons 3
```


```powershell
conda run --no-capture-output -n spaceguard-py311 python -m pytest -v -s tests/test_03_satellite.py
```
Alternative sans pytest : `conda run --no-capture-output -n spaceguard-py311 python -m unittest -v tests.test_03_satellite`.

## Critères d'acceptation
Vérifier 70 % au début, 100 % à 36 min, 0 W solaire en éclipse et environ 70 % en fin d'orbite.

## Travail personnel
Explique avec tes mots le rôle de ce bloc, ses hypothèses, un exemple d'entrée et une sortie. Modifie un paramètre de simulation et vérifie les résultats sans casser les tests de référence.
