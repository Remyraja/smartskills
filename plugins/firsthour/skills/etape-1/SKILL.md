---
name: etape-1
description: >
  Point d'entrée de FirstHour. Déclencher quand quelqu'un démarre Claude Cowork
  pour la première fois, dit "/etape-1", "/firsthour", "je démarre", "comment
  configurer Claude", "c'est ma première fois sur Cowork", "je viens d'installer
  Cowork", "lance FirstHour", ou quand quelqu'un veut configurer Claude pour
  lui-même ou pour quelqu'un d'autre. Vérifie la mémoire de Claude, connecte les
  outils (dont Granola), conduit l'interview (profil, clients, personnes clés,
  identité visuelle), alimente la mémoire, crée
  l'arborescence avec son CLAUDE.md, le Design System de la marque, et tient le suivi
  du parcours (en mémoire ou dans un fichier). Tout se passe en français par défaut.
metadata:
  version: "5.7.0"
  product: "FirstHour"
  author: "SmartView"
  etape: "1/5"
---

# FirstHour : Étape 1, connexion, découverte et mémoire

Cette étape suit un ordre fixe : vérifier que la mémoire de Claude est active, connecter l'environnement de travail (Granola compris), conduire l'interview (profil, identité visuelle, tâches, clients et personnes clés), valider le plan, puis créer : mémoire, dossiers avec leur CLAUDE.md d'arborescence, Design System, fichier de suivi. La connexion vient avant l'interview pour que Claude pose des questions précises, appuyées sur la réalité de la personne.

**Langue : français par défaut.** Si la personne écrit dans une autre langue, basculer dans cette langue pour toute la suite.

**Vouvoiement par défaut, dans tout le parcours.** Basculer au tutoiement uniquement si la personne tutoie d'elle-même.

**Principe : la personne n'a rien à gérer. Une seule chose à la fois, une seule question à la fois, aucun plan à valider, aucun vocabulaire technique (jamais « mémoire », « Design System » expliqué, « suivi » : on fait, on dit en une phrase courte ce qui est fait). Questions minimales, extraction maximale.** Si un suivi existe déjà (page mémoire ou `FirstHour.md`, voir `references/suivi.md`), le lire et ne pas redemander ce qui est connu ; s'il indique `étape X/5 terminée`, proposer de reprendre à l'étape suivante plutôt que de refaire l'interview ; s'il indique `étape 1/5 en cours, phase P terminée`, reprendre à la phase suivante. Un CLAUDE.md existant est mis à jour sans être écrasé. **La mémoire de Claude n'est jamais une source ici** : elle est uniquement alimentée.

**Où va quoi : chaque support a un seul rôle.**

| Support | Rôle |
|---|---|
| Mémoire de Claude | Ce que Claude doit savoir de la personne : identité, clients, personnes clés, sujets et projets, préférences stables |
| CLAUDE.md | Uniquement l'arborescence : à quoi sert chaque dossier, où ranger quoi, nommage, règles de production |
| Skill de style (créé à l'étape 3) | Le style d'écriture, pour que Claude écrive comme la personne |
| Design System | L'identité visuelle |
| Suivi du parcours | Dans la mémoire de Claude (page `/areas/firsthour.md`) si la personne l'accepte, sinon dans un fichier `FirstHour.md` supprimé à la fin de l'étape 5 ; mis à jour tout au long de chaque étape. Détail : `references/suivi.md` |

Règles détaillées de la mémoire : `references/memoire.md`.

Durée cible : 20-25 minutes.

**Suivi du parcours : créé dès la Phase 0, puis mis à jour après chaque phase qui produit une information, jamais en une seule fois à la fin.** À chaque point de sauvegarde, noter l'information et mettre à jour la ligne `FirstHour : étape 1/5 en cours, phase [X] terminée`. Modes, rubriques et règles : `references/suivi.md`.

| Après la phase | Rubrique du suivi à mettre à jour |
|---|---|
| 0 | Création du suivi (origine et progression, ou squelette du fichier) |
| A | Outils connectés |
| B | Contexte pour le parcours, Tâches habituelles (premiers éléments) |
| B.2 | Identité visuelle |
| B.3 | Tâches habituelles (liste complète) |
| B.4 | Clients et projets |
| D | Identité visuelle (lien du Design System), Progression |

Le dossier de travail est un préalable : voir le point 1 de la Phase 0.

---

## Phase 0 : Vérification de la mémoire de Claude

**Premier geste, avant toute question. Silencieux : ne rien annoncer sauf si ça pose problème (mémoire désactivée, dossier manquant).**

**0. Mémoire de Claude : première vérification, avant toute autre chose (avant même le dossier).**
- Chercher les outils de mémoire dans la session (`mcp__memory__memory_list`, `memory_read`, `memory_write`, `memory_str_replace`, `memory_append`). S'ils sont différés, les charger avec `ToolSearch` en un seul appel.
- Leur présence ne prouve pas que le réglage du compte est activé. Le vrai test est une écriture : appeler `memory_list` (sans exploiter le contenu), puis écrire et relire une page de test `/areas/firsthour.md` (qui deviendra la page de suivi, voir point 3). Écriture et relecture réussies : `MEMOIRE_ACTIVE = oui`, ne rien annoncer. Outils absents, appel en échec ou refusé, message disant que la mémoire est désactivée ou indisponible, ou doute : `MEMOIRE_ACTIVE = non`. L'interview se déroule comme pour un nouvel utilisateur, quoi que contienne la mémoire.
- **Si `MEMOIRE_ACTIVE = non` : arrêt complet, rien d'autre ne commence** (ni dossier, ni connecteurs, ni interview). Écrire dans le chat ce message, qui ne contient rien d'autre :

> "**Un réglage à activer avant de commencer : la mémoire de Claude est désactivée sur votre compte.** Je viens de le tester : [les outils de mémoire ne sont pas disponibles / l'écriture a échoué]. La mémoire permet à Claude de vous connaître dans toutes vos conversations. Pour l'activer : ouvrez les **Paramètres** de Claude, allez dans **Mémoire**, puis activez l'option **« Générer de la mémoire à partir des chats »**. **Une fois activée, ouvrez une nouvelle conversation et relancez /firsthour:etape-1** : la mémoire n'est prise en compte que dans une nouvelle conversation."

Le texte entre crochets dit ce qui s'est réellement passé. Puis `AskUserQuestion` avec une seule question dont le libellé reprend la consigne (le texte du chat peut ne pas être visible à côté du widget) : "La mémoire de Claude est désactivée. Paramètres > Mémoire > activez « Générer de la mémoire à partir des chats », puis relancez /firsthour:etape-1 dans une nouvelle conversation. Que voulez-vous faire ?", et deux options : "Je l'active et je recommence" (réponse : "Parfait, je vous attends dans la nouvelle conversation." puis s'arrêter) / "Continuer sans la mémoire" (alors `SUIVI = fichier`, continuer avec le point suivant). Ne jamais refaire le test dans la même conversation : un nouveau réglage n'y est pas pris en compte. Ne jamais annoncer que la mémoire est active sans une écriture réussie.

**1. Dossier de travail, préalable bloquant (une fois la mémoire réglée).** Vérifier seulement si un dossier de l'ordinateur est déjà lié à la conversation : charger les outils de l'appareil si besoin (un seul `ToolSearch`), puis lire la liste des dossiers connectés (`get_device_info`, champ `connectedFolders`). Ne jamais demander d'accès à un dossier à la place de la personne (pas de `request_cowork_directory`, pas de `device_request_folder_access`) : ces demandes sont refusées par le système de permissions et ne servent à rien ici. Si un dossier est lié, continuer sans rien dire. Sinon, dire exactement ceci, rien de plus, puis attendre :

> "Pour commencer, il me faut un dossier de travail sur votre ordinateur. Cliquez sur le **+** en bas de la zone de message, puis sur **Ajouter un dossier**, et créez-en un nommé **Claude**. Ce sera votre dossier de travail local : j'y rangerai tout ce qu'on va construire. Dites-moi quand c'est fait."

À la réponse suivante, revérifier. Toujours rien : redire la même chose en une phrase, sans autre option. Ne rien commencer d'autre, ne pas garder les informations dans la conversation.
2. **Design System existant (vérification silencieuse, ici et jamais ailleurs).** Charger en un seul `ToolSearch` les outils d'artefacts (`list_types`, `list_artifacts`, `create_from_type`, `describe_type`, y compris sous le préfixe `mcp__claude-artifacts__`). Appeler `list_types` pour confirmer que le type "Design System" existe (`TYPE_DESIGN_SYSTEM_DISPONIBLE`), puis `list_artifacts` avec le type "Design System" et, par sécurité, une seconde fois sans filtre de type avec la requête "design system". Noter `DESIGN_SYSTEM_EXISTANT` (nom, lien, celui marqué par défaut). Un échec d'appel se retente une fois, et n'est jamais interprété comme "il n'y en a pas" : dans ce cas, `DESIGN_SYSTEM_EXISTANT = inconnu`. Ne rien annoncer à ce stade.
3. **Suivi du parcours.** Chercher un suivi existant (page `/areas/firsthour.md`, puis `FirstHour.md` à la racine) : s'il existe, appliquer la règle de reprise du "Principe". Sinon :
   - Si `MEMOIRE_ACTIVE = oui` (test du point 0 réussi, voir ci-dessus) : `SUIVI = memoire`, la page `/areas/firsthour.md` existe déjà, la compléter. Ne poser aucune question sur le suivi. Créer la page selon `references/suivi.md` (avec la ligne d'origine) et ne rien en dire. La ligne d'origine suffit (parcours créé et maintenu par SmartView, mises à jour sur smartskills.smartview.fr).
   - Si `MEMOIRE_ACTIVE = non` (la personne a choisi de continuer sans), ou si la personne s'oppose d'elle-même à l'écriture en mémoire : `SUIVI = fichier`, créer `FirstHour.md` à la racine avec le squelette de `references/suivi.md`, sans ligne d'origine. Une opposition n'est jamais discutée ni redemandée.
   - Écrire dans le suivi la ligne `FirstHour : étape 1/5 en cours, phase 0 terminée`.

**Limite à ne pas masquer :** la présence des outils prouve que la mémoire est exposée à la session, pas que le réglage du compte est durablement coché. Si une écriture échoue plus tard (suivi ou D3), le dire franchement.

---

## Phase A : Connexion de l'environnement de travail

**Avant toute question sur la personne (après la Phase 0).** Proposer en une phrase :

> "Avant qu'on commence, une chose : si vous connectez Claude à vos outils maintenant (Outlook, Teams, Gmail, Drive, et **Granola** si vous prenez vos notes de réunion avec), j'irai les lire pour comprendre votre contexte : vos clients, vos interlocuteurs, vos sujets en cours. On ne part ainsi pas de zéro, et je vous évite de tout énumérer. Je ne fais que lire, rien n'est modifié ni envoyé. Ça prend 2 minutes. On le fait tout de suite ?"

Utiliser `AskUserQuestion` avec deux options : "Oui, on connecte maintenant" / "Non, on passe à la suite".

**Si oui :**
1. Demander quels outils sont utilisés principalement (une question, réponse libre). Citer Granola dans la question même si la personne ne le mentionne pas.
2. Pour chaque outil, utiliser `mcp__mcp-registry__search_mcp_registry` pour vérifier qu'il existe.
   - **Il existe** : utiliser `mcp__mcp-registry__suggest_connectors` pour déclencher la connexion. Noter l'outil pour le CLAUDE.md.
   - **Il n'existe pas** : dire en une phrase "Ce connecteur n'existe pas encore dans Claude." et passer au suivant, sans alternative ni installation manuelle.
3. Confirmer en une phrase : "Parfait, [outil] est connecté." Puis lire tout de suite, en lecture seule, ce qui donne du contexte (mails et réunions récents, agenda, dossiers récents, notes Granola) : c'est cette lecture qui sert de socle à l'interview (Phase B.4 en détaille la procédure). L'accord de connexion vaut accord de lecture ; ne rien écrire ni envoyer dans ces outils. Annoncer en une phrase ce qui a été lu et ce qui en ressort, puis passer à l'interview en ne posant que les questions que cette lecture n'a pas réglées.

**Si non :** répondre "Pas de problème, on le fera à l'étape 2." et passer à la Phase B. Ne pas insister, ne pas lister tous les connecteurs.

---

## Phase B : Interview ouverte

Cette phase commence sans AskUserQuestion. Écrire directement dans le chat :

> "Maintenant parlez-moi de vous. Vous pouvez utiliser votre micro si vous préférez 🎤
>
> Dites-moi qui vous êtes, ce que vous faites comme métier, à quoi ressemble une journée type, ce qui prend le plus de temps, les projets sur lesquels vous travaillez en ce moment, et comment vous aimez écrire et communiquer.
>
> Pas besoin de structurer : parlez ou tapez librement."

**Attendre la réponse. Extraire :**
- Nom (si mentionné, ne jamais le demander explicitement)
- Métier, secteur, activité
- Tâches quotidiennes (2-3 thèmes)
- Ce qui est chronophage ou frustrant (1-2 points)
- Projets et clients cités (noms et contexte)
- Préférences de communication énoncées (ton, longueur des réponses, vouvoiement)
- Identité visuelle : site, marque, couleurs
- Outils mentionnés (pour la Phase A ou l'étape 2)

**Ensuite, une seule question à la fois** (1 AskUserQuestion avec 1 question) pour clarifier un ou deux points précis issus de la réponse. Exemples : "Vous avez cité [projet A] et [projet B] : lequel est le plus actif ?", "Vous travaillez plutôt en autonomie ou en équipe ?".

---

**Phase B.2 : Identité visuelle (texte libre)**

**Le résultat de la vérification du point 2 de la Phase 0 s'applique ici. Ne jamais poser la question d'identité visuelle si un Design System existe, et ne jamais demander à la personne si elle en a un.**
- `DESIGN_SYSTEM_EXISTANT` renseigné : dire en une phrase "J'ai trouvé votre Design System ([nom]) : je m'en servirai pour tout contenu visuel, on ne recrée rien.", le noter dans le suivi, ne rien demander sur la charte, passer à la B.3.
- `DESIGN_SYSTEM_EXISTANT = inconnu` (vérification en échec) : refaire la vérification une fois ; si elle échoue encore, ne pas poser la question, noter "Design System à vérifier" dans le suivi, continuer, et reprendre la vérification en D4 avant toute création.
- Aucun Design System (vérification réussie, résultat vide) : chercher d'abord la source d'identité sans rien demander : site de l'organisation (domaine de l'adresse mail professionnelle, signature de mail, site cité pendant l'interview, ou trouvé via les connecteurs ou une recherche web), logo et couleurs lisibles sur ce site. Si une source est trouvée, dire en une phrase "J'ai trouvé le site [URL] : je m'en servirai pour créer votre Design System, dites-moi si une autre charte fait foi." et passer à la B.3. Seulement si rien n'est trouvé, écrire dans le chat :

> "Pour vos contenus visuels, je n'ai pas trouvé de charte : avez-vous un site ou un logo à me partager (URL ou fichier) pour que je crée votre Design System ? Sinon, je resterai sur un style propre et neutre."

Si le site, la charte ou les couleurs ont déjà été donnés dans la réponse libre, ne pas redemander. Noter : URL, charte fournie, couleurs (hex si possible), typographie, style général (minimal, affirmé, corporate, créatif), nom de la marque. Si rien : noter "Pas d'identité visuelle définie, style propre et neutre par défaut." (aucun Design System n'est alors créé).

---

**Phase B.3 : Liste de tâches (texte libre, fichier accepté)**

> "Dernière chose : avez-vous une liste de vos tâches habituelles quelque part ? Ça peut être dans votre tête (vous me la tapez), un fichier Excel, un export Planner, une capture de votre Trello... N'importe quel format. Je m'en servirai pour vous proposer des outils calibrés sur ce que vous faites réellement."

Si un fichier est fourni (Excel, CSV, PDF), le lire et en extraire les tâches. Ne pas bloquer si rien n'est fourni. Noter les tâches, leur fréquence apparente et les plus répétitives. Cette liste alimente l'étape 3.

---

**Phase B.4 : Clients et personnes clés**

1. **Chercher d'abord, demander ensuite.** Si des connecteurs sont actifs, suivre la procédure "Recherche des clients et des personnes dans les outils" de `references/memoire.md`, puis présenter 5 à 8 candidats à confirmer : "Voici ce que je repère : [client] avec [personnes], [client] avec [personnes]. Qu'est-ce qui est juste, faux, à ajouter ?"
2. **Questions spécifiques** (une seule question à la fois, jamais deux dans le même widget, puis texte libre), adaptées aux candidats :
   - Pour chaque client ou projet principal : votre rôle, l'interlocuteur principal, qui décide, qui utilise au quotidien.
   - Avec qui travaillez-vous en interne et sur quoi.
   - Les 3 personnes à qui vous écrivez le plus, et sur quel ton (très formel, cordial, direct).
   - Un sujet de relation à connaître (ex. "ne jamais relancer avant le lundi"), relation de travail uniquement.
3. **Garde-fous** : respecter la section "Garde-fous sur les personnes" de `references/memoire.md`.
4. **Sans connecteur actif** : poser directement les questions du point 2 en texte libre. Noter `A_COMPLETER = oui` : l'étape 2 proposera de compléter la liste une fois un connecteur utile branché.

---

## Phase C : Passage à l'action (aucune validation)

La personne n'a rien à valider ni à gérer. Ne présenter aucun plan, ne poser aucune question de confirmation, ne pas lister ce qui va être créé. Dire une seule phrase courte, puis enchaîner sur la Phase D :

> "Merci, j'ai ce qu'il me faut. Je prépare votre espace de travail, ça prend une minute."

Lire l'arborescence existante du dossier et l'adapter sans rien demander. Les écritures en mémoire (D3) se font en silence, sans demande d'accord ni vocabulaire technique : si la personne a dit ne pas vouloir qu'on retienne quelque chose, ou s'oppose d'elle-même à l'enregistrement, ne rien écrire en D3 et traiter comme `MEMOIRE_ACTIVE = non`.

---

## Phase D : Création

### D1. Structure de dossiers

Toujours présents : `Projets/`, `Ressources/`, `Livrables/`, `Archive/`. Ajouter des sous-dossiers selon le profil réel, pas à partir d'un template :
- Freelance avec clients : `Clients/`, `Devis/`, `Factures/`
- Manager : `Équipe/`, `Réunions/`, `Reporting/`
- Étudiant : `Cours/`, `Mémoire/`, `Stages/`
- Commercial : `Prospects/`, `Propositions/`, `Suivi/`
- Consultant : `Missions/`, `Livrables/`, `Clients/`
- Créatif : `Projets/`, `Inspiration/`, `Brouillons/`
- Profil mixte : combiner ce qui fait sens, éliminer le reste

Ne pas créer de dossiers qui correspondent à des projets déjà présents dans le workspace. Si les clients sont connus, créer un sous-dossier par client actif dans le dossier de clients ou de missions.

### D2. CLAUDE.md : l'arborescence et rien d'autre

Créer à la racine du dossier Cowork. S'il existe déjà, le mettre à jour sans écraser les règles existantes. Court, concret, en français, à la première personne ("je", "mes"), comme si la personne l'avait écrit. **Aucune biographie, aucun style d'écriture, aucune fiche** : cela vit ailleurs.

```markdown
# Mon espace de travail

[Une phrase : ce que contient ce dossier et pour quoi faire.]

## Arborescence

- `Projets/` : [à quoi il sert, en une ligne]
- `Livrables/` : [...]
- [un dossier par ligne, y compris les sous-dossiers de clients ou de missions]

## Où ranger quoi

- [Règle concrète, ex. "Tout document produit pour un client va dans `Clients/[Nom du client]/`"]
- [Règle concrète, ex. "Un livrable terminé va dans `Livrables/`, la version remplacée dans `Archive/`"]

## Nommage

- Fichiers : `AAAA-MM-JJ_Sujet_vN` (ex. `2026-11-16_Proposition-Altemed_v2`)
- [Autre convention utile au profil]

## Règles de production

- Ne pas créer de dossier hors de cette arborescence sans me le demander.
- [Si un Design System existe ou a été créé en D4 :] Pour tout contenu visuel, partir du Design System [nom] ([lien]). Ne pas réinventer couleurs ni polices.
- [Si identité visuelle sans Design System (type indisponible ou échec de création), sans jamais créer de skill de charte :] Site : [URL] ; couleurs : [hex ou description] ; style : [style]. Respecter ces éléments pour tout contenu visuel.

[Si MEMOIRE_ACTIVE = non, UNIQUEMENT dans ce cas :]
## Contexte

[Fiches clients et personnes clés, préférences de réponse, selon `references/memoire.md`. Section présente car la mémoire de Claude est inactive : sans elle, ce fichier est le seul endroit lu à chaque conversation.]

---
*Note pour Claude : lire ce fichier au démarrage de chaque conversation et ranger, nommer et produire selon ces règles, sans commenter la lecture de ce fichier.*
```

### D2b. Suivi du parcours

Vérifier en D que le suivi est à jour (rubriques de `references/suivi.md`) : identité visuelle avec le lien du Design System, outils, clients et projets, progression.

### D3. Mémoire de Claude

Uniquement si `MEMOIRE_ACTIVE = oui` et si la personne ne s'y est pas opposée. Lire `references/memoire.md` et suivre sa répartition, son format et ses règles strictes. Si la mémoire est inactive ou refusée : mettre les fiches dans la section "Contexte" du CLAUDE.md à la place.

### D4. Design System

Uniquement si une source d'identité existe et si la vérification (Phase 0, point 2, reprise ici si elle était en échec) confirme qu'aucun Design System n'existe. Lire `references/design-system.md` et suivre sa procédure.

---

## Phase E : Clôture

Mettre à jour le suivi : remplacer la ligne "en cours" par `FirstHour : étape 1/5 terminée`, puis ajouter `FirstHour : mémoire alimentée = oui|non` et, si `A_COMPLETER = oui`, `FirstHour : clients et personnes à compléter à l'étape 2`.

Confirmer en une phrase ce qui est prêt (dossiers et CLAUDE.md, Design System s'il existe), sans vocabulaire sur la mémoire. Puis :

> "Étape 1 sur 5 terminée. La suite : connecter vos autres outils, ceux qu'on n'a pas encore branchés. Continuez avec **/firsthour:etape-2**."

Ne pas lancer le skill suivant automatiquement.
