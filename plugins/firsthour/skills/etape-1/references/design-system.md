# Création du Design System (étape 1, D4)

## Conditions

Créer un Design System uniquement si toutes ces conditions sont réunies :
- une source d'identité existe : charte fournie (fichier ou lien), site, couleurs ou logo décrits ;
- aucun Design System n'existe déjà (`DESIGN_SYSTEM_EXISTANT` vide, vérifié en Phase 0 et rappelé en B.2) ;
- le type "Design System" est disponible (`TYPE_DESIGN_SYSTEM_DISPONIBLE = oui`) ;
- l'identité est celle de la personne ou de son organisation, jamais l'imitation de l'identité d'un tiers.

Si la personne n'a aucune identité visuelle : ne rien créer, noter "style propre et neutre par défaut".

## Procédure

1. **Réunir la matière avant de créer.** Charte fournie lue en entier. Sinon site récupéré avec `WebFetch` (couleurs et polices réelles tirées des feuilles de style, logo). Sinon description donnée par la personne. Une charte fournie prime sur le site. Ne rien inventer : ce qui manque est signalé comme manquant.
2. **Créer.** Appeler `create_from_type` avec le type "Design System", titre "Design System [nom de la marque]". Lire les instructions que le résultat renvoie et remplir le contenu exactement comme elles l'indiquent (publication des fichiers en mode `patch`, un appel à la fois).
3. **Garder privé.** Ne pas partager le Design System.
4. **Dire en une phrase** ce qui a été créé et ce qui est incomplet (ex. "polices non trouvées, à compléter").

## En cas d'échec

Si le type n'est pas créable ou si la création échoue : le dire en une phrase et conserver l'identité dans la section "Règles de production" du CLAUDE.md et dans la section "Identité visuelle" du FirstHour.md (variante sans Design System : site, couleurs, organisation, style). Ne créer aucun skill de charte graphique.
