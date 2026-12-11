---
name: etape-2
description: >
  Deuxième étape de FirstHour. Déclencher après "/etape-1" ou "/firsthour",
  quand la personne dit "étape 2", "/etape-2", "/connect", "je veux connecter
  mes autres outils", "comment brancher Claude à mes applis", ou quand un
  utilisateur FirstHour passe à la phase outils secondaires. Récupère le contexte
  du suivi du parcours FirstHour sans rien redemander. Se concentre sur les outils qui n'ont pas
  encore été connectés à l'étape 1. Ne redemande jamais ce qui a déjà été dit.
metadata:
  version: "2.6.0"
  product: "FirstHour"
  author: "SmartView"
  etape: "2/5"
---

# FirstHour — Étape 2 : Autres outils

Tout ce qui a été dit à l'étape 1 est connu — on ne redemande rien.

L'environnement de travail principal a peut-être déjà été connecté à l'étape 1. Cette étape couvre le reste : les outils secondaires, spécialisés, ou ceux que la personne n'avait pas pensé à mentionner.

Durée cible : 10 minutes.

**Suivi du parcours.** Détecter le mode : si la page mémoire `/areas/firsthour.md` existe (liste de la mémoire), c'est le mode mémoire ; sinon, si un `FirstHour.md` existe à la racine du dossier de travail, c'est le mode fichier ; sinon, le dire en une phrase ("Je ne retrouve pas le suivi de votre parcours FirstHour.") et proposer de relancer **/firsthour:etape-1** (si la personne préfère continuer, ne poser que les questions minimales). Lire le suivi au début de l'étape. Après chaque phase qui produit une information, la noter dans le suivi et mettre à jour la ligne `FirstHour : étape 2/5 en cours, phase [X] terminée`, remplacée par `étape 2/5 terminée` en clôture. Règles et format : `references/suivi.md` de l'étape 1. Ici : outils connectés notés après la Phase D, clients et personnes après la Phase D.2.

---

## Phase A — Contexte

Lire le suivi (voir "Suivi du parcours" ci-dessus). Identifier la rubrique "Outils connectés" :
- Si des outils sont déjà listés → les mentionner et partir de là : "Vous avez déjà [outil A] et [outil B] connectés. Voyons ce qu'on peut ajouter."
- Si la section est vide ou absente → traiter comme si rien n'était connecté, reprendre depuis le début.

Repérer aussi, dans les lignes de progression du suivi, la ligne `FirstHour : clients et personnes à compléter à l'étape 2` : si elle est présente, la Phase D.2 s'applique une fois un connecteur utile branché.

---

## Phase B — Identification des outils manquants

Une phrase d'intro :

> "Claude peut faire bien plus que répondre à vos questions : il peut lire vos emails, vos tâches, votre agenda, et agir dedans directement. Quels outils utilisez-vous que vous n'avez pas encore connectés ?"

Si des outils ont été mentionnés dans l'interview mais pas encore connectés, les proposer directement — sans redemander.

Exemples à citer si la personne hésite : "Granola pour vos comptes rendus de réunion, Notion pour les notes, ClickUp ou Asana pour les tâches, HubSpot ou Zoho si vous gérez des clients, Slack ou Teams pour la messagerie, Google Calendar pour l'agenda..."

Ne proposer que des outils plausibles au vu du profil. Pas de liste exhaustive.

---

## Phase C — Vérification de disponibilité

Pour chaque outil mentionné, utiliser `mcp__mcp-registry__search_mcp_registry` pour vérifier s'il existe dans l'écosystème Claude.

- **S'il existe** → le noter comme disponible, passer à la Phase D.
- **S'il n'existe pas** → dire en une phrase : "Ce connecteur n'existe pas encore dans Claude." Passer à l'outil suivant. Ne rien proposer d'autre, ne pas s'y attarder.

---

## Phase D — Présentation et connexion

Tableau simple : outil / ce que Claude pourra faire en une phrase concrète — uniquement pour les outils confirmés disponibles en Phase C. Demander lesquels activer via `AskUserQuestion`.

Utiliser `mcp__mcp-registry__suggest_connectors` pour chaque outil sélectionné.

---

## Phase D.2 — Complément clients et personnes (conditionnel)

Condition : la ligne "clients et personnes à compléter" figure dans le suivi **et** un connecteur utile (Granola, messagerie, agenda, Teams ou Slack) est maintenant actif. Sinon, passer à la Phase E.

1. Proposer en une phrase : "Maintenant que [outil] est connecté, je peux retrouver vos clients et vos interlocuteurs pour compléter ce qu'on avait laissé de côté. Deux minutes ?" Si la personne refuse, passer à la suite sans insister.
2. Lire `${CLAUDE_PLUGIN_ROOT}/skills/etape-1/references/memoire.md` et suivre sa procédure de recherche, ses garde-fous sur les personnes et ses règles d'écriture.
3. Refaire le test de mémoire de l'étape 1 (Phase 0 : liste de la mémoire, sans exploiter son contenu). Si la mémoire est active et validée, écrire les nouvelles fiches (sans doublon avec l'existant) ; sinon, les ajouter dans la section "Contexte" du CLAUDE.md.
4. Compléter la rubrique "Clients et projets" du suivi et supprimer la ligne "à compléter".

---

## Phase E — Mise à jour du suivi

Ajouter ou compléter la rubrique "Outils connectés" du suivi :

```markdown
## Outils connectés
- [outil 1] — [ce que Claude peut faire concrètement]
- [outil 2] — [ce que Claude peut faire concrètement]
```

Mettre à jour la ligne de progression : `FirstHour : étape 2/5 terminée`.

---

## Phase F — Clôture

> "Vos outils sont connectés. La suite : créer vos raccourcis personnalisés — des skills calibrés sur vos tâches réelles. Continuez avec **/firsthour:etape-3**."
