# Cahier des charges — SpaceGuard

## Contexte
Mini-projet n°4, « Chaîne de transmission de télémétrie sécurisée avec détection d'anomalies ». Source : liste officielle Mini-projets (Ingénierie spatiale), pages 2–3. Cours séance 4 : OBC, EPS, ADCS, TCS, communications. TD : chaîne émission/réception, bilan de liaison.

## Objectif et périmètre
Satellite virtuel → génération de données → trame et HMAC → canal UDP local perturbé → station au sol → alertes → campagne quantitative → interface. La simulation n'inclut ni RF réelle, ni propagation orbitale, ni système de vol certifié.

## Exigences et traçabilité

| ID | Exigence | Module | Jalon / test |
|---|---|---|---|
| RF01 | Télémétrie simulée | satellite.py | 03 / test_03 |
| RF02 | Construire et décoder des trames | protocol.py | 04 / test_04 |
| RF03 | Authentifier les trames par HMAC | security.py | 05 / test_05 |
| RF04 | Communication par sockets | transport.py | 06 / test_06 |
| RF05 | Cinq anomalies injectables | channel.py | 07 / test_07 |
| RF06 | Détecter anomalies et journaliser | detector.py | 08 / test_08 |
| RF07 | Mesurer détection et faux positifs | evaluation.py | 09 / test_09 |
| RF08 | Campagne automatique reproductible | tests | 09 / tous |
| EXT01 | Comparaison IA / seuils | learning.py | 10 / test_10 |
| EXT02 | Interface de supervision | dashboard/app.py | 11 / essai manuel |
| EXT03 | Dossier de livraison | docs, README | 12 |

## Exigences non fonctionnelles
Exécution sur Python ≥3.11, cœur sans dépendances externes, graines fixes, modularité, journal JSON/CSV, aucun matériel, aucune connexion à un satellite réel. Les anomalies sont exclusivement injectées sur les données fictives locales.

## Architecture (flux)
```
Satellite (EPS / TCS / ADCS)
  → OBC virtuel (frame)
  → HMAC-SHA256
  → canal simulé (UDP 127.0.0.1 en option)
  → station au sol (vérification avant acceptation)
  → alertes + télémétrie acceptée
  → campagne et dashboard
```
Module ML séparé : fenêtres synthétiques → Isolation Forest → évaluation et comparaison avec règles.

## Critères de réussite
Les six scénarios doivent s'exécuter; la classe d'alerte primaire attendue doit être détectée dans chaque scénario injecté; pas d'alerte nominale sur les cas prévus; rapport de détection et faux positifs exporté; tests de bout en bout via UDP local. Les chiffres seront rapportés pour le périmètre testé et non généralisés à un vrai satellite.
