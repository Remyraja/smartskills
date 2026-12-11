---
name: etape-3
description: >
  Troisième étape de FirstHour. Déclencher après "/etape-2" ou "/connect",
  quand la personne dit "étape 3", "/etape-3", "/myskills", "je veux créer mes
  outils", "comment créer un skill", "aide-moi à automatiser mes tâches", ou
  quand un utilisateur FirstHour passe à la co-création. Lit le profil depuis
  le suivi du parcours, conduit une discovery de cas d'usage, propose 2 skills métier et un skill de style sur
  mesure, les co-crée et les teste en direct. Ne redemande jamais ce qui a déjà
  été dit.
metadata:
  version: "3.0.0"
  product: "FirstHour"
  author: "SmartView"
  etape: "3/5"
---

# FirstHour — Étape 3 : Mes skills

Cette étape crée 2 skills métier sur mesure, plus un skill qui reprend le style d'écriture, testés en direct. L'utilisateur repart avec des outils installables en un clic qui fonctionnent immédiatement.

Durée cible : 25 minutes.

**Suivi du parcours.** Détecter le mode : si la page mémoire `/areas/firsthour.md` existe (liste de la mémoire), c'est le mode mémoire ; sinon, si un `FirstHour.md` existe à la racine du dossier de travail, c'est le mode fichier ; sinon, le dire en une phrase ("Je ne retrouve pas le suivi de votre parcours FirstHour.") et proposer de relancer **/firsthour:etape-1** (si la personne préfère continuer, ne poser que les questions minimales). Lire le suivi au début de l'étape. Après chaque phase qui produit une information, la noter dans le suivi et mettre à jour la ligne `FirstHour : étape 3/5 en cours, phase [X] terminée`, remplacée par `étape 3/5 terminée` en clôture. Règles et format : `references/suivi.md` de l'étape 1. Ici : après la discovery (cas d'usage retenus : rang, tâche, gain estimé, avec qui la partager), après la validation (skills choisis), après le packaging (skills installés).

---

## Phase A — Contexte

Lire le suivi : contexte, tâches habituelles, clients et projets, outils connectés, identité visuelle (en mode mémoire, compléter au besoin par `/profile.md`, `/topics/` et `/areas/`). Ne redemander rien.

**Vérifier si une identité visuelle a été collectée à l'étape 1** (rubrique "Identité visuelle" du suivi). Si la rubrique renvoie vers un **Design System** : les skills produits doivent mentionner dans leur SKILL.md : "Si le contenu est visuel, partir du Design System de la personne (couleurs, polices, composants) : ne pas inventer de style." Sinon, ne rien ajouter. Ne jamais créer de skill de charte graphique : l'identité visuelle vit dans le Design System.

> "On va créer vos propres outils — des raccourcis que vous déclenchez juste en décrivant votre tâche, et Claude sait exactement quoi faire. À la fin, vous aurez des fichiers à installer en un clic."

---

## Phase B — Discovery des cas d'usage

**Ne pas deviner les cas d'usage à partir du profil métier — les trouver par la méthode.**

Si une liste de tâches a été fournie à l'étape 1 (saisie manuelle ou fichier uploadé), la transmettre comme contexte de départ à la discovery — elle accélère considérablement l'identification des cas d'usage à fort potentiel.

Activer le skill `firsthour:usecase-discovery` pour conduire une discovery structurée. Ce skill pose les bonnes questions pour identifier où Claude peut apporter le plus de valeur selon le contexte réel de la personne.

**La discovery se conduit dans la continuité du parcours** : vouvoiement, contexte du suivi déjà connu. Ne pas redemander le rôle, le métier ni les tâches déjà documentées — commencer directement là où l'information manque.

Ce que la discovery doit produire ici :
- 3 à 5 cas d'usage qualifiés sur des éléments réels (filtres : chronophage, répétitif, partageable), classés par valeur estimée (ROI : gain de temps, valeur annuelle, effort de mise en place)
- Pour chaque cas : le point de départ (ce que la personne a en main), le résultat attendu, ce qui change d'une fois à l'autre, avec qui le partager, et un exemple réel anonymisé quand il existe
- Un mini-diagnostic court (ce que la personne va pouvoir faire, ce qui évolue dans son métier, par où commencer), à lui présenter avant de créer les skills

**À partir des résultats de la discovery**, sélectionner les 2 cas d'usage qui valent le plus (classement par ROI de la discovery, validé par la personne ; en cas de blocage technique, passer au suivant) et les formuler en skills concrets :

> "D'après notre échange, voici les 2 outils qui me semblent les plus utiles pour vous : [A] et [B]. Je vous montre ce que ça donne avant de les créer — vous me dites si c'est juste."

Formuler avec précision — pas "gestion emails" mais "écrire un email de relance à un client qui n'a pas répondu depuis 10 jours".

Maximum 2 skills métier (le skill de style, E2, s'y ajoute). Si la personne en demande plus, noter dans le suivi pour une prochaine session.

---

## Phase C — Approfondissement

Pour chaque skill, 2-3 questions précises si des points restent flous après la discovery :
1. Le point de départ : qu'est-ce que la personne a en main quand elle commence ?
2. Le résultat attendu : format, longueur, ton ?
3. Ce qui change d'une fois à l'autre ?

Maximum 3 questions par skill — via AskUserQuestion si plusieurs à poser en même temps, en texte libre si une seule suffit.

---

## Phase D — Validation

> "Voilà ce que je vais créer. [Skill 1] : [description + exemple de phrase pour le déclencher]. [Skill 2] : [...]. Et un troisième qui écrit comme vous : je vous demanderai pour cela un ou deux textes de vous. Ça vous convient ?"

Utiliser `AskUserQuestion` : "Oui, on crée ça" / "Je veux ajuster [skill]".

---

## Phase E — Création et packaging

### E1. Écrire le SKILL.md

Instructions pour Claude à l'impératif, avec le pourquoi derrière chaque étape. La description est le déclencheur automatique — inclure les phrases exactes et variantes naturelles. Si la discovery a fourni un exemple réel anonymisé, l'utiliser comme exemple du skill et pour le test en direct.

Appliquer les règles anti-IA pour tous les exemples de sorties : pas de tirets cadratins, pas de listes systématiques, pas de formules creuses.

```markdown
---
name: [nom-en-kebab-case]
description: >
  [Phrases exactes que la personne utiliserait, avec variantes naturelles.]
metadata:
  version: "0.1.0"
  author: "[prénom]"
---

# [Nom du skill]

[Une phrase qui explique ce que fait ce skill et pourquoi il aide.]

## Ce qu'il te faut

[Inputs concrets et courts.]

## Ce que je fais

[Instructions à l'impératif, étape par étape, avec le raisonnement.]

## Le résultat

[Format, longueur, ton — précis et spécifique.]

## Exemple

Input : "[exemple réaliste]"

Output : "[exemple naturel, direct, sans style IA]"
```

### E2. Skill de style d'écriture

Créer ce skill en plus des 2 skills métier. Demander d'abord la matière (texte libre, facultatif) :

> "Pour que Claude écrive comme vous, collez-moi un ou deux textes que vous avez écrits vous-même : un mail envoyé, un post, une note. 150 mots suffisent. Idéalement un texte pour un client et un pour un collègue."

Si une messagerie est connectée, proposer d'aller chercher 3 mails envoyés récents, uniquement avec l'accord de la personne. Retirer ou anonymiser noms de tiers, chiffres et détails confidentiels des extraits retenus. Si rien n'est fourni, ne pas créer le skill et proposer d'en refaire un plus tard avec 2 ou 3 textes. Le style d'écriture n'entre ni dans la mémoire ni dans le suivi : il devient un skill. Il est packagé et présenté avec les autres en E3.

À partir de ces textes, écrire un skill qui reproduit le style de la personne : registre, longueur et rythme des phrases, ouvertures et clôtures, ponctuation, vocabulaire récurrent, ce qu'elle n'écrit jamais. Reprendre ses tournures réelles plutôt que des adjectifs vagues ("direct" ne suffit pas : dire comment).

```markdown
---
name: mon-style-ecriture
description: >
  Écrit dans le style de [prénom] : mails, messages, posts, comptes rendus, tout
  texte qu'elle ou il enverra sous son nom. Déclencher pour : "écris ça comme
  moi", "dans mon style", "rédige un mail pour moi", "réponds à ce message",
  "rédige un post", "retouche mon texte", et pour tout brouillon destiné à être
  envoyé par [prénom].
metadata:
  version: "0.1.0"
  author: "[prénom]"
---

# Mon style d'écriture

Ce skill fait écrire Claude comme [prénom], pour que les textes envoyés sonnent comme les siens.

## Ma voix

- Registre : [formel, cordial, direct, avec un exemple de tournure réelle]
- Phrases : [longueur, rythme, habitudes]
- Ouvertures et clôtures : [formules réellement utilisées]
- Ponctuation : [habitudes, ce qui est absent, ex. pas de tirets cadratins]
- Vocabulaire : [mots et expressions récurrents, mots à éviter]

## Selon le destinataire

[Vouvoiement ou tutoiement, registre pour un client, un collègue, un supérieur, si la matière le permet. Sinon omettre cette section.]

## Comment écrire

- Écrire à la première personne, comme [prénom], sans embellir ni ajouter de formules creuses.
- Reproduire le rythme et les tournures ci-dessus plutôt qu'un style générique de rédaction.
- Rester aussi court que ses textes habituels.

## Exemples

[2 à 3 extraits courts, anonymisés, tirés des textes fournis.]

## Ce que tu ne dois jamais faire

- Ajouter des formules d'IA ("J'espère que ce message vous trouve bien", listes systématiques, conclusions emphatiques).
- Changer de registre sans raison.
```

**Tester en direct avant le packaging** : rédiger un message de 4 à 5 lignes sur un sujet banal de son quotidien dans ce style et demander "Ça sonne comme vous ?". Ajuster le SKILL.md selon la réponse. Dire en une phrase que c'est un premier profil construit sur peu de textes, qui s'affinera en lui fournissant des corrections ou d'autres textes.

### E3. Packaging et présentation

**Détecter d'abord la plateforme** — les outils d'archivage ne sont pas les mêmes. Sur Windows, `zip`, `mkdir -p` et `/tmp` n'existent pas : utiliser PowerShell.

macOS / Linux (bash) :

```bash
OUTPUTS=$(pwd)

# Pour chaque skill (le skill de style compris) :
mkdir -p /tmp/[nom-skill]/[nom-skill]
# Écrire le SKILL.md via Write à ce chemin, puis :
cd /tmp/[nom-skill] && zip -r /tmp/[nom-skill].skill . -x "*.DS_Store"
cp /tmp/[nom-skill].skill $OUTPUTS/[nom-skill].skill
```

Windows (PowerShell) :

```powershell
# Pour chaque skill :
$staging = Join-Path $env:TEMP "[nom-skill]\[nom-skill]"
New-Item -ItemType Directory -Force $staging | Out-Null
# Écrire le SKILL.md via Write à ce chemin, puis :
Compress-Archive -Path (Join-Path $env:TEMP "[nom-skill]\[nom-skill]") -DestinationPath ".\[nom-skill].zip" -Force
Rename-Item ".\[nom-skill].zip" -NewName "[nom-skill].skill" -Force
```

Présenter avec `mcp__cowork__present_files` en un seul appel.

> "Voici vos skills. Cliquez sur 'Save skill' sur chacun pour les installer — disponibles dans toutes vos conversations à partir de maintenant."

**Si le packaging échoue** : présenter le contenu brut du SKILL.md dans le chat avec instruction de copier manuellement.

---

## Phase F — Mise à jour du suivi et clôture

Compléter dans le suivi la rubrique "Skills installés" (l'étape 5 s'en servira pour les conseils finaux) :

```markdown
## Skills installés
- [skill 1] — [ce qu'il fait en une phrase]
- [skill 2] — [ce qu'il fait en une phrase]
- mon-style-ecriture — écrit comme la personne (si créé)
```

Mettre à jour la ligne de progression : `FirstHour : étape 3/5 terminée`.

Puis :

> "Vos skills sont prêts. La suite : 2 automatisations qui tournent en arrière-plan sans que vous ayez à y penser. Continuez avec **/firsthour:etape-4**."
