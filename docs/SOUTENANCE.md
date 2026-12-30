# Plan de soutenance proposé (à adapter à la durée annoncée)

1. Contexte et problématique : télémétrie satellitaire, intégrité, anomalies.
2. Exigences officielles et périmètre logiciel.
3. Architecture satellite → canal → station.
4. Trame, authentification HMAC, compteurs et délais.
5. Injection des cinq anomalies : nominal puis corruption puis coupure en direct.
6. Campagne et métriques : matrice de confusion, résultats réellement obtenus, limites.
7. Extension IA (si testée) : caractéristiques, entraînement sur normal, test séparé, comparaison aux seuils.
8. Conclusion : apport, limites, perspectives (protocole CCSDS authentique, liaison orbitale, gestion de clés).

### Répartition possible (à confirmer)
Bilel : contexte, architecture, sécurité et IA.
Wissem : canal, station, tests et démonstration.
Les deux étudiants doivent pouvoir expliquer chaque bloc.

### Démo de secours
Si le dashboard est indisponible, lancer la CLI en local :
`python -u -m spaceguard simulate --scenario corruption --udp`, puis `python -u -m spaceguard evaluate --udp`.
