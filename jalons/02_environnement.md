# Jalon 02 — Créer un environnement indépendant

## Objectif pédagogique
Conda isole les versions Python et dépendances du projet. Le cœur n'utilise que la bibliothèque standard.

## Fichiers à ouvrir dans VS Code
README.md, pyproject.toml, requirements.txt

## Étapes
1. Lire le code concerné et identifier les entrées/sorties.
2. Exécuter la démonstration ci-dessous depuis la racine du projet.
3. Comparer le résultat aux critères d'acceptation.
4. Exécuter les tests du jalon (si prévus).
5. Reporter votre résultat dans docs/JOURNAL.md avant le jalon suivant.


```powershell
conda --version
git --version
Get-PSDrive D
conda create -n spaceguard-py311 python=3.11 -y
conda run --no-capture-output -n spaceguard-py311 python -m pip install -r requirements.txt
git init
```


```powershell
conda run --no-capture-output -n spaceguard-py311 python -u -m spaceguard.jalons 2
```


## Critères d'acceptation
Exécuter les commandes d'installation ci-dessous. Python 3.11 attendu.

## Travail personnel
Explique avec tes mots le rôle de ce bloc, ses hypothèses, un exemple d'entrée et une sortie. Modifie un paramètre de simulation et vérifie les résultats sans casser les tests de référence.
