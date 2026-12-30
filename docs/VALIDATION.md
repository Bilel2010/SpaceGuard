# Validation de la version de référence

Exécution dans l'environnement de préparation Linux / Python 3.12.16 / NumPy 2.3.5 / scikit-learn 1.8.0. Ne pas confondre ces résultats avec une validation sur le PC Windows du binôme.

## Cœur obligatoire
- 28 tests unittest compatibles pytest réussis (y compris tests UDP locaux et IA).
- Campagne UDP locale : 30 essais (5 graines × 6 scénarios), 25 TP, 5 TN, 0 FP, 0 FN, F1 = 1,00, taux de faux positifs = 0.
- Unité : essai complet. La classe primaire attendue est retrouvée dans les 30 essais. Des alertes secondaires sont possibles (ex. GAP après une trame altérée). Les injections sont fixes et faciles à reproduire, pas une preuve de détection générale ni de sûreté réelle.
- Le corpus synthétique n'est pas constitué de données de vol.

## Extension IA
Voir reports/reference_ml.json : sur 240 fenêtres synthétiques indépendantes, Isolation Forest F1 ≈ 0,778, rappel 0,70, FPR ≈ 0,033; baseline de seuil F1 ≈ 0,947. Les seuils choisis a priori sont particulièrement adaptés au modèle synthétique. On ne peut pas conclure à la supériorité du ML ou à une généralisation à la télémétrie réelle. Ce module ne remplace jamais le HMAC.

## Dashboard
Code Python compilé sans erreur. Streamlit n'était pas installé dans l'environnement de préparation, donc aucun test d'exécution du navigateur n'a été réalisé. Suivre le jalon 11 sur le PC Windows. Le lancement UI peut requérir l'installation des dépendances optionnelles.

## Reproduire
Depuis la racine du dépôt, suivre les fiches puis lancer :
- `python -m unittest discover -v` (ou `python -m pytest -v -s` après installation).
- `python -u -m spaceguard evaluate --udp --repeats 5`.
- `python -u -m spaceguard ml` (après installation scikit-learn).
- `python -m streamlit run dashboard/app.py` (après installation Streamlit).

Les rapports reference_* sont des résultats réellement exécutés ici. Les rapports campaign.* sont générés chez vous.
