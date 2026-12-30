# Crédits, hypothèses et validation

## Photographies et identité
Les six photographies annotées ont été reprises du support fourni pour ce cours :
`sous-systemes_satellitaire.pptx`. Les annotations font partie des illustrations du cours.
Le recadrage d’affichage est effectué en CSS.

- cubesat.jpg : CubeSat éjecté depuis l’ISS — NASA.
- ground_station.jpg : antenne de Wallops Island — NASA.
- solar_panel.jpg : panneau solaire THEMIS — NASA.
- obc.jpg : CubeSat FUTABA — NASA (illustration du cours).
- adcs.jpg : capteurs d’Europa Clipper — NASA/JPL-Caltech.
- thermal.jpg : protections thermiques de NISAR — NASA/JPL-Caltech.

Ces images illustrent les concepts du cours ; elles ne représentent pas le satellite simulé
CUBESAT-01. L’identité graphique SpaceGuard (monogramme SG, palette, mise en page) est
originale et indépendante. Aucun logo d’agence spatiale, aucune affiliation suggérée.
Les crédits sont présents dans l’interface. Les images restent locales, sans API ni
téléchargement au lancement. Avant une diffusion publique, vérifier les droits des
illustrations des supports de cours.

## Validation technique
Le backend original du starter est inchangé. L’interface a été testée dans un environnement
Linux, avec tests unitaires existants (28/28), Streamlit AppTest (six pages, six scénarios UDP,
HMAC altéré, entraînement IA, campagne de 30 essais) et rendu Chromium pour les captures.
La vérification de l’installation dans l’environnement Conda Windows reste à réaliser.

## Limites scientifiques
- Télémétrie et délais de transport synthétiques ; UDP en boucle locale, non RF.
- HMAC = intégrité + authentification avec une clé partagée de démonstration, pas chiffrement.
- Prévention de rejeu dépendante de la session et des séquences.
- Expérience IA indépendante, entraînement normal et test synthétique distinct ; aucun
  modèle de vol certifié ni détection IA en temps réel.
- Les règles par seuils surpassent Isolation Forest sur ce jeu synthétique de référence.
- 30 essais déterministes à partir de six scénarios ; performance non généralisable.
