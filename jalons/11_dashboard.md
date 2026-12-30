# Jalon 11 — Supervision Streamlit

## Objectif pédagogique
Le dashboard lance des scénarios intégrés en temps virtuel, présente les mesures acceptées, affiche les alertes et exporte les résultats. Onglet IA : expérience synthétique séparée.

## Fichiers à ouvrir dans VS Code
dashboard/app.py

## Étapes
1. Lire le code concerné et identifier les entrées/sorties.
2. Exécuter la démonstration ci-dessous depuis la racine du projet.
3. Comparer le résultat aux critères d'acceptation.
4. Exécuter les tests du jalon (si prévus).
5. Reporter votre résultat dans docs/JOURNAL.md avant le jalon suivant.


```powershell
conda run --no-capture-output -n spaceguard-py311 python -m pip install -r requirements-dashboard.txt
conda run --no-capture-output -n spaceguard-py311 python -m streamlit run dashboard/app.py
```


```powershell
conda run --no-capture-output -n spaceguard-py311 python -u -m spaceguard.jalons 11
```


## Critères d'acceptation
Changer de scénario, vérifier les alertes, télécharger le CSV, tester l'onglet IA.

## Travail personnel
Explique avec tes mots le rôle de ce bloc, ses hypothèses, un exemple d'entrée et une sortie. Modifie un paramètre de simulation et vérifie les résultats sans casser les tests de référence.

Test interface manuel : vérifier le scénario nominal, l'altération, la coupure et les exports. La validation du navigateur devra être faite sur votre machine.
