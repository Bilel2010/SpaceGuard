# SpaceGuard — Satellite Telemetry Security & Anomaly Detection

**ENET'Com | Ingénierie spatiale  
Projet académique proposé : Bilel Abid .

Le dépôt contient le code complet de référence et un parcours de 12 jalons. Le but est de **comprendre puis exécuter** chaque bloc, le tester, noter les résultats et seulement ensuite avancer. Ce n'est pas un système de vol, ni un réseau réel, ni une implémentation certifiée CCSDS.

## Début rapide sous Windows (VS Code + PowerShell)

1. Extraire ce ZIP vers `D:\Projets\SpaceGuard` (ou un autre dossier). Veiller à ouvrir le dossier contenant ce README, pas son parent.
2. Ouvrir ce dossier avec VS Code, puis Terminal > Nouveau terminal (PowerShell).
3. Suivre **jalons/01_conception.md** et **jalons/02_environnement.md**.
4. Lancer les démos numérotées et leurs tests. La racine du projet doit être le répertoire courant.

```powershell
conda --version
git --version
conda create -n spaceguard-py311 python=3.11 -y
conda run --no-capture-output -n spaceguard-py311 python -m pip install -r requirements.txt
conda run --no-capture-output -n spaceguard-py311 python -u -m spaceguard.jalons 1
conda run --no-capture-output -n spaceguard-py311 python -u -m spaceguard.jalons 2
```

Si Conda n'est pas reconnu, ouvrir Anaconda Prompt, ou exécuter depuis cet environnement `conda init powershell`, puis relancer le terminal. Ne pas recréer l'environnement AutoDiag Agent. Si l'installation de pytest est indisponible, les jalons 1 à 9 se lancent avec la bibliothèque standard, et les tests unittest intégrés fonctionnent sans installation.

## Parcours

| Jalon | Guide | Validation |
|---|---|---|
| 01 | Conception et exigences | Lecture et compréhension |
| 02 | Environnement | Python et projet disponibles |
| 03 | Satellite virtuel | Modèle EPS/TCS/ADCS et tests |
| 04 | Format de trame | JSON canonique, validation |
| 05 | Intégrité HMAC | Vérification et altération |
| 06 | Transport UDP local | Émission/réception localhost |
| 07 | Canal perturbé | 5 anomalies + nominal |
| 08 | Station au sol | Alertes, mode reprise |
| 09 | Campagne quantitative | CSV/JSON, métriques, tests |
| 10 | IA (extension) | Isolation Forest sur fenêtres synthétiques |
| 11 | Dashboard (extension) | Streamlit et supervision |
| 12 | Livraison | Validation, documentation, GitHub, présentation |

## Démo intégrée (après le jalon 8)

```powershell
conda run --no-capture-output -n spaceguard-py311 python -u -m spaceguard simulate --scenario corruption --udp
conda run --no-capture-output -n spaceguard-py311 python -u -m spaceguard evaluate --repeats 5 --udp
conda run --no-capture-output -n spaceguard-py311 python -m pytest -v -s
```

Autres scénarios : `normal`, `loss`, `duplicate`, `replay`, `outage`. Le canal virtuel est le mode par défaut; `--udp` utilise des sockets locales. Le temps, les pertes et les délais sont simulés, et non mesurés sur un lien radio.

Option de test hors ligne :

```powershell
conda run --no-capture-output -n spaceguard-py311 python -m unittest discover -v
```

## Modules optionnels
Installer le ML puis le dashboard seulement après validation de la partie obligatoire.

```powershell
conda run --no-capture-output -n spaceguard-py311 python -m pip install -r requirements-ml.txt
conda run --no-capture-output -n spaceguard-py311 python -u -m spaceguard ml
conda run --no-capture-output -n spaceguard-py311 python -m pip install -r requirements-dashboard.txt
conda run --no-capture-output -n spaceguard-py311 python -m streamlit run dashboard/app.py
```

## Structure
- `spaceguard/`: modules Python de référence, CLI, démonstrations.
- `jalons/`: fiches pédagogiques, commandes et critères d'acceptation.
- `tests/`: tests unittest compatibles pytest.
- `dashboard/`: interface interactive.
- `scenarios/`: catalogue des injections.
- `docs/`: cahier des charges, protocole, journal, validation, présentation.
- `reports/`: rapports générés et exemples vérifiés.
- `run_jalon.ps1`: raccourci PowerShell facultatif, pas nécessaire aux commandes ci-dessus.

## Limites essentielles
Clé HMAC de démonstration publique, identité/session fixées pour l'expérience, état anti-rejeu non persistant. Le protocole refuse les séquences anciennes, y compris certains réordonnancements légitimes. Les lacunes sont signalées dès la trame valide suivante, sans tampon ou délai de réordonnancement. Le timeout se mesure en temps virtuel, les pertes attendues de visibilité ne sont pas simulées orbitalement. La campagne fixe les perturbations à des séquences connues et répète avec des graines différentes pour les mesures; ce n'est pas une estimation de performance réelle. L'IA est un laboratoire séparé sur fenêtres synthétiques indépendantes : aucune donnée de vol et aucun usage du modèle à la place du HMAC.
