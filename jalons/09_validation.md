# Jalon 09 — Mesurer la robustesse

## Objectif pédagogique
Un essai complet est une observation binaire : anomalie injectée oui/non, alerte émise oui/non. Le taux de correspondance primaire vérifie aussi la bonne classe. Les alertes secondaires sont conservées.

## Fichiers à ouvrir dans VS Code
spaceguard/evaluation.py, reports/

## Étapes
1. Lire le code concerné et identifier les entrées/sorties.
2. Exécuter la démonstration ci-dessous depuis la racine du projet.
3. Comparer le résultat aux critères d'acceptation.
4. Exécuter les tests du jalon (si prévus).
5. Reporter votre résultat dans docs/JOURNAL.md avant le jalon suivant.


```powershell
conda run --no-capture-output -n spaceguard-py311 python -u -m spaceguard.jalons 9
```


```powershell
conda run --no-capture-output -n spaceguard-py311 python -m pytest -v -s tests/test_09_evaluation.py
```
Alternative sans pytest : `conda run --no-capture-output -n spaceguard-py311 python -m unittest -v tests.test_09_evaluation`.

## Critères d'acceptation
30 essais par défaut (5 graines × 6 scénarios). Générer campaign.json et campaign.csv. Calculer TP/TN/FP/FN, précision, rappel, F1 et FPR.

## Travail personnel
Explique avec tes mots le rôle de ce bloc, ses hypothèses, un exemple d'entrée et une sortie. Modifie un paramètre de simulation et vérifie les résultats sans casser les tests de référence.
