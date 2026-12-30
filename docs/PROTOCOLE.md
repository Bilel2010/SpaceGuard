# Protocole SpaceGuard v1

Une enveloppe JSON encodée UTF-8 contient deux clés: body et hmac.

Le body contient version (1), satellite_id, session_id, sequence (1..2^32-1), timestamp UTC ISO 8601, payload (objet JSON). La signature couvre le body entier après sérialisation canonique (clés triées, séparateurs compacts, UTF-8, pas de NaN). HMAC-SHA256 = 32 octets, encodés ici en 64 caractères hexadécimaux. La protection n'est pas un chiffrement.

La station valide le format, recalcule le HMAC et compare avec compare_digest; seulement ensuite, elle contrôle identité, session et séquence. Le compteur doit augmenter strictement; dernière séquence répétée = DUPLICATE, séquence inférieure = OLD_SEQUENCE, saut = GAP. L'alerte GAP est une lacune observée, pas une preuve de perte radio. Une trame HMAC invalide ne fait pas avancer l'état et peut donc entraîner une alerte GAP secondaire. Le timeout est basé sur le temps depuis la dernière trame nouvelle et valide. L'absence de contact planifiée peut inhiber ce contrôle via tick(expected_contact=False).

Hypothèses : session initialisée d'un commun accord, pas de redémarrage ni de rollover, pas de réordonnancement admis, clé de démonstration publique. En cas de redémarrage, l'état anti-rejeu devrait être restauré de manière authentifiée; en production, la gestion des clés, des sessions et du cycle de vie des compteurs nécessite une conception dédiée. Le timestamp est stocké et authentifié, pas une preuve de fraîcheur. Aucun chiffrement, aucune garantie contre la saturation. Le format s'inspire de la structure d'un paquet spatial, mais n'est pas un paquet CCSDS binaire conforme.

### Lecture
- Document officiel transmis par l'enseignante, sujet 4.
- Documentation Python : https://docs.python.org/3/library/hmac.html
- Documentation Python : https://docs.python.org/3/library/socket.html
- Documentation scikit-learn : https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.IsolationForest.html
