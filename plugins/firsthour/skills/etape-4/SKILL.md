---
name: etape-4
description: >
  Quatrième étape de FirstHour. Déclencher après "/etape-3" ou "/myskills",
  quand la personne dit "étape 4", "/etape-4", "crée mes automatisations",
  "je veux une veille automatique", "programme une tâche", ou quand un
  utilisateur FirstHour passe à la création de tâches planifiées. Lit le
  le suivi du parcours, propose 2 tâches programmées adaptées au profil, les crée et
  confirme le planning. Ne redemande jamais ce qui a déjà été dit.
metadata:
  version: "1.5.0"
  product: "FirstHour"
  author: "SmartView"
  etape: "4/5"
---

# FirstHour — Étape 4 : Tâches programmées

Cette étape crée 2 tâches automatiques qui tournent en arrière-plan sans que la personne ait à y penser. L'une est toujours une veille hebdomadaire sur son sujet principal. L'autre est choisie selon son profil.

Durée cible : 10 minutes.

**Suivi du parcours.** Détecter le mode : si la page mémoire `/areas/firsthour.md` existe (liste de la mémoire), c'est le mode mémoire ; sinon, si un `FirstHour.md` existe à la racine du dossier de travail, c'est le mode fichier ; sinon, le dire en une phrase ("Je ne retrouve pas le suivi de votre parcours FirstHour.") et proposer de relancer **/firsthour:etape-1** (si la personne préfère continuer, ne poser que les questions minimales). Lire le suivi au début de l'étape. Après chaque phase qui produit une information, la noter dans le suivi et mettre à jour la ligne `FirstHour : étape 4/5 en cours, phase [X] terminée`, remplacée par `étape 4/5 terminée` en clôture. Règles et format : `references/suivi.md` de l'étape 1. Ici : après chaque tâche programmée créée.

---

## Phase A — Contexte

Lire le suivi (en mode mémoire, compléter au besoin par `/profile.md`, `/topics/` et `/areas/`). Identifier :
- Le sujet ou domaine principal de la personne (pour la veille)
- La tâche la plus répétitive ou la plus chronophage mentionnée (pour la deuxième automatisation)
- Les clients et interlocuteurs principaux (rubrique "Clients et projets") : les utiliser nommément quand une tâche porte sur des clients (relances, veille sur un client, briefing). Ne pas chercher d'autres détails en mémoire : les tâches programmées doivent être autonomes, donc y inscrire les noms utiles
- Les outils connectés (ils peuvent enrichir les tâches programmées)

Ne redemander rien.

---

## Phase B — Proposition des 2 tâches (AskUserQuestion)

Présenter les 2 tâches en texte libre avant de demander confirmation :

> "Je vais créer 2 automatisations qui tournent sans que vous ayez à y penser :
>
> **1. Veille hebdomadaire sur [sujet principal]** — chaque [jour proposé], je fais une recherche web sur les dernières actualités de [sujet], je résume les 3 à 5 points les plus pertinents pour vous et je vous les envoie directement dans Cowork.
>
> **2. [Nom de la deuxième tâche]** — [description concrète adaptée au profil].
>
> Je peux ajuster le sujet, le jour ou la fréquence si vous voulez."

Utiliser `AskUserQuestion` avec : "C'est bon, on crée ça" / "Je veux ajuster".

**Choisir la deuxième tâche selon le profil :**
- Étudiant / en mémoire → résumé hebdomadaire de l'avancement du mémoire (bilan des tâches complétées)
- Commercial → briefing lundi matin : opportunités en cours + relances à faire cette semaine
- Manager → récap vendredi : ce qui a avancé, ce qui est bloqué, priorités semaine suivante
- Consultant → veille concurrentielle sur le secteur d'un client actif
- Freelance → rappel de relance des clients de la rubrique "Clients et projets" sans réponse depuis plus de 7 jours
- Rédacteur / créatif → idées de sujets hebdomadaires issues de la veille sur leur thème
- Profil généraliste → synthèse hebdomadaire des tâches Cowork : terminées, en cours, en retard

Si le profil ne correspond à aucune catégorie, proposer un briefing du lundi matin personnalisé comme deuxième tâche par défaut.

---

## Phase C — Création des tâches

Créer les 2 tâches via `mcp__scheduled-tasks__create_scheduled_task`.

### Tâche 1 — Veille hebdomadaire

```
taskName: veille-[sujet-kebab-case]
cronExpression: 0 8 * * 1  (lundi 8h, ajuster selon préférence)
description: |
  Effectue une veille hebdomadaire sur le sujet suivant : [sujet principal de la personne].

  Étapes :
  1. Lance une recherche web avec les termes : "[mots-clés du sujet]"
  2. Identifie les 3 à 5 actualités ou publications les plus récentes et pertinentes
  3. Pour chaque résultat : titre, source, date, résumé en 2 phrases max, et pourquoi c'est pertinent pour [prénom]
  4. Rédige un rapport de veille concis, direct, sans introduction creuse
  5. Commence directement par les résultats

  Contexte : [prénom] est [rôle/métier], suit ce sujet pour [raison extraite du suivi].
  Style : direct, professionnel, vocabulaire technique assumé.
```

### Tâche 2 — Tâche adaptée au profil

```
taskName: [nom-kebab-case]
cronExpression: [selon la tâche choisie]
description: |
  [Instructions self-contained, impératives, sans référence à la session courante.
   Inclure : objectif, étapes, contexte minimal sur la personne, format de sortie attendu.]
```

---

## Phase D — Confirmation

Après création, confirmer simplement :

> "C'est en place. [Tâche 1] tournera chaque lundi à 8h. [Tâche 2] tournera [fréquence]. Vous pouvez les ajuster ou les déclencher manuellement depuis le menu Tâches de Cowork."

---

## Phase E — Mise à jour du suivi

Compléter la rubrique "Tâches programmées" du suivi :

```markdown
## Tâches programmées
- [tâche 1] — [fréquence] — [ce qu'elle produit]
- [tâche 2] — [fréquence] — [ce qu'elle produit]
```

Mettre à jour la ligne de progression : `FirstHour : étape 4/5 terminée`.

---

## Phase F — Clôture

> "Vos automatisations sont actives. La dernière étape, c'est votre tableau de bord en temps réel — un artifact visuel qui se recharge avec vos vraies données. Continuez avec **/firsthour:etape-5**."
