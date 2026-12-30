# Jalon 01 — Comprendre et figer le périmètre

## Objectif pédagogique
Lire les exigences RF01–RF08 et expliquer le trajet d'une trame, la différence entre HMAC et chiffrement et les cinq anomalies.

## Fichiers à ouvrir dans VS Code
docs/CAHIER_DES_CHARGES.md, docs/PROTOCOLE.md

## Étapes
1. Lire le code concerné et identifier les entrées/sorties.
2. Lire le cahier des charges ; la commande facultative ci-dessous ne sera exécutable qu'après le jalon 02.
3. Comparer le résultat aux critères d'acceptation.
4. Exécuter les tests du jalon (si prévus).
5. Reporter votre résultat dans docs/JOURNAL.md avant le jalon suivant.


```powershell
conda run --no-capture-output -n spaceguard-py311 python -u -m spaceguard.jalons 1
```


## Critères d'acceptation
Aucune installation. Dessiner l'architecture et remplir le journal.

## Travail personnel
Explique avec tes mots le rôle de ce bloc, ses hypothèses, un exemple d'entrée et une sortie. Modifie un paramètre de simulation et vérifie les résultats sans casser les tests de référence.
