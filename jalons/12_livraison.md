# Jalon 12 — Reproduire, documenter et publier

## Objectif pédagogique
Le livrable contient code, résultats, documentation et démonstration. Identifier les limites et distinguer résultats locaux, références et simulations.

## Fichiers à ouvrir dans VS Code
README.md, docs/VALIDATION.md, docs/JOURNAL.md, docs/SOUTENANCE.md

## Étapes
1. Lire le code concerné et identifier les entrées/sorties.
2. Exécuter la démonstration ci-dessous depuis la racine du projet.
3. Comparer le résultat aux critères d'acceptation.
4. Exécuter les tests du jalon (si prévus).
5. Reporter votre résultat dans docs/JOURNAL.md avant le jalon suivant.


```powershell
conda run --no-capture-output -n spaceguard-py311 python -m pytest -v -s
conda run --no-capture-output -n spaceguard-py311 python -u -m spaceguard evaluate --udp --repeats 5
git status
git add .
git commit -m "SpaceGuard academic prototype validated"
```
Créer ensuite votre propre dépôt GitHub vide et suivre ses instructions de connexion. Ne pas pousser de secrets ni déclarer une certification.


```powershell
conda run --no-capture-output -n spaceguard-py311 python -u -m spaceguard.jalons 12
```


## Critères d'acceptation
Relancer tous les tests, campagne UDP, puis vérifier les fichiers de résultat et les captures avant livraison.

## Travail personnel
Explique avec tes mots le rôle de ce bloc, ses hypothèses, un exemple d'entrée et une sortie. Modifie un paramètre de simulation et vérifie les résultats sans casser les tests de référence.
