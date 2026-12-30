# Jalon 05 — Signer et vérifier

## Objectif pédagogique
Le HMAC-SHA256 authentifie les octets du body avec une clé partagée. Le récepteur ne fait confiance au compteur qu'après vérification. La clé de démonstration est publique et ne doit jamais servir à un vrai système.

## Fichiers à ouvrir dans VS Code
spaceguard/security.py

## Étapes
1. Lire le code concerné et identifier les entrées/sorties.
2. Exécuter la démonstration ci-dessous depuis la racine du projet.
3. Comparer le résultat aux critères d'acceptation.
4. Exécuter les tests du jalon (si prévus).
5. Reporter votre résultat dans docs/JOURNAL.md avant le jalon suivant.


```powershell
conda run --no-capture-output -n spaceguard-py311 python -u -m spaceguard.jalons 5
```


```powershell
conda run --no-capture-output -n spaceguard-py311 python -m pytest -v -s tests/test_05_security.py
```
Alternative sans pytest : `conda run --no-capture-output -n spaceguard-py311 python -m unittest -v tests.test_05_security`.

## Critères d'acceptation
Observer la trame valide puis PASS : altération détectée. Vérifier également le test de clé incorrecte.

## Travail personnel
Explique avec tes mots le rôle de ce bloc, ses hypothèses, un exemple d'entrée et une sortie. Modifie un paramètre de simulation et vérifie les résultats sans casser les tests de référence.
