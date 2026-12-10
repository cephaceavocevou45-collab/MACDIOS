# Registre d’audit de sécurité MACDIOS

Date de la première vérification : 22 novembre 2026  
Périmètre : application MACDIOS, frontend React, backend Django/DRF, API et domaine public Railway.  
Référence de méthode : guide de test d’intrusion Web fourni par le propriétaire du projet.

## Règles d’audit

- Autorisation limitée à l’application MACDIOS et à son domaine public.
- Les vérifications de production sont passives ou utilisent des requêtes HTTP publiques sans données métier.
- Aucun scan de ports ou d’adresses partagées Railway, aucune tentative de connexion, aucun changement de données et aucun test de paiement réel.
- Les journaux, paramètres d’environnement, bases de données et comptes de production ne sont pas accessibles dans cet audit local.
- Un résultat est marqué « vérifié » seulement lorsque son observation ou son test est documenté. La revue statique ne remplace pas un test dynamique.

## État des phases

| Phase | État | Résumé |
|---|---|---|
| 1. Reconnaissance et configuration | Partielle | HTTPS, en-têtes publics et quelques réglages Django examinés ; configuration de production et `check --deploy` non vérifiés. |
| 2. Cartographie | Partielle | Routes Django/DRF et surface HTTP publique recensées ; inventaire complet du frontend et des services Railway restant à faire. |
| 3. Tests OWASP | Partielle | Des GET anonymes ont confirmé le refus d’accès aux listes protégées ; isolation inter-commerçants et autres tests OWASP non réalisés. |
| 4. Analyse approfondie | Partielle | Revue statique ciblée et vérification des scans automatisés CI ; historique Git et analyse SAST complète non audités. |
| 5. Corrections et contre-tests | Non réalisée | Aucun défaut de sécurité confirmé n’a encore été corrigé pendant cette phase d’audit. |

## Observations vérifiées

### Production HTTP

- Le domaine `soothing-perception-production-e842d339.up.railway.app` répond en HTTPS avec HTTP 200 à la racine.
- L’URL HTTP répond par une redirection 301 vers HTTPS.
- En-têtes observés sur la racine : HSTS `max-age=31536000; includeSubDomains`, CSP, `X-Frame-Options: DENY`, `X-Content-Type-Options: nosniff`, `Referrer-Policy: strict-origin-when-cross-origin` et une `Permissions-Policy` limitant caméra, microphone et géolocalisation à l’origine.
- Des requêtes GET sans authentification vers `/api/auth/csrf/`, `/api/sante/`, `/api/schema/` et `/api/docs/` ont répondu en HTTP 200 lors de la dernière vérification. Le schéma OpenAPI et son interface de documentation sont publiquement accessibles. Un examen en lecture seule du schéma a montré des routes et métadonnées techniques ; aucune donnée de commerçant n’a été observée. Les exemples et les détails de chaque opération restent à examiner.
- Des GET sans session sur `/api/produits/`, `/api/clients/`, `/api/admin/utilisateurs/` et `/api/admin/paiements-fedapay/` ont tous répondu HTTP 401. Ces requêtes n’ont retourné aucune liste métier.
- Une vérification antérieure a reçu HTTP 504 sur les routes API alors que la racine restait en 200 ; les mêmes routes API ont ensuite répondu en 200. C’est un incident intermittent confirmé, mais sa cause n’est pas établie.

### Revue statique ciblée

- Django impose explicitement `DEBUG=False`, un `SECRET_KEY` défini, des hôtes et origines CORS exacts, des cookies d’authentification sécurisés, une redirection HTTPS et un HSTS d’au moins un an lorsque l’environnement est reconnu comme production.
- Le backend applique par défaut `IsAuthenticated`. Les vues de données examinées limitent leurs querysets au commerçant connecté et les opérations d’écriture associent les objets au commerçant de la session.
- L’authentification utilise des cookies JWT HttpOnly, Secure et SameSite=None en production. Les requêtes avec cookie vérifient le jeton CSRF. Les jetons d’accès expirent en cinq minutes ; la rotation et la liste noire des jetons de rafraîchissement sont activées.
- Les vues publiques repérées concernent notamment inscription, connexion, CSRF, statut de maintenance, état de santé, version, vérification publique de reçus et webhook FedaPay. Elles nécessitent une revue individuelle, notamment pour confirmer les limites de débit et la validation de signature des webhooks.
- `.env` est ignoré par Git et n’est pas suivi dans l’arbre actuel. Une recherche locale de motifs courants de clés privées et jetons n’a rien signalé dans les dossiers source parcourus. L’historique Git n’a pas été scanné.
- La CI du dépôt a réussi sur le changement récent : tests backend avec seuil de couverture, tests de concurrence PostgreSQL, Ruff, génération/validation OpenAPI, `pip-audit`, ESLint, `npm audit` et build Vite. Cela ne constitue pas un audit OWASP complet.

## Constats et priorités

### SEC-01 — Indisponibilité intermittente de l’API

- **Catégorie :** disponibilité / exploitation, pas encore une vulnérabilité de sécurité confirmée.
- **Criticité provisoire :** élevée pour la disponibilité si le problème se reproduit ; cause inconnue.
- **Preuve :** HTTP 504 observé sur `/api/auth/csrf/` et `/api/sante/`, puis HTTP 200 sur ces routes lors de contrôles ultérieurs.
- **À vérifier :** journaux du service backend Railway au même horodatage, santé du déploiement, connexions PostgreSQL, redémarrages et métriques. Aucune cause ne peut être déduite des seuls contrôles HTTP.

### SEC-02 — Schéma et documentation API publics

- **Catégorie :** exposition d’informations de surface d’attaque.
- **Criticité provisoire :** faible ; aucune donnée de commerçant n’a été observée dans cette vérification.
- **Preuve :** `/api/schema/` et `/api/docs/` répondent en HTTP 200 sans session.
- **Preuve :** le schéma expose les chemins et méthodes de l’API ; aucun contenu métier n’a été observé.
- **À vérifier :** décider si cette documentation publique est voulue. Si elle ne l’est pas, restreindre ou désactiver ces routes en production, puis contre-tester.

### OPS-01 — Avertissements de configuration vus dans des journaux antérieurs

- **Catégorie :** résilience et sauvegarde.
- **Criticité provisoire :** à confirmer.
- **Preuve disponible :** capture de journaux Railway fournie antérieurement indiquant `REDIS_URL` absent et sauvegardes S3 désactivées.
- **Limite :** ces valeurs n’ont pas été revalidées dans Railway pendant cet audit. L’absence de sauvegarde distante augmente le risque de perte de données ; l’absence de Redis fait utiliser le cache PostgreSQL partagé et peut accroître sa charge.

## Suite de l’audit

1. Obtenir les journaux backend Railway autour des 504 pour confirmer leur cause et la disponibilité actuelle.
2. Examiner le schéma OpenAPI public, les permissions effectives de chaque endpoint et les protections du webhook FedaPay.
3. Compléter la cartographie des routes React, des formulaires, des téléversements, des appels externes et des services Railway.
4. Exécuter des tests contrôlés sur des comptes de test distincts pour l’isolation des données et les catégories OWASP, sans toucher aux données réelles ni initier de paiements réels.
5. Compléter SAST, analyse des dépendances et scan des secrets incluant l’historique Git ; corriger les constats confirmés et ajouter des contre-tests.
