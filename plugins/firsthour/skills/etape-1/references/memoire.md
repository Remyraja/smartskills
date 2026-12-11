# Règles de la mémoire de Claude et des fiches (étape 1, D3, et étape 2, complément)

Ce fichier est la référence unique pour tout ce qui touche à la mémoire de Claude et aux fiches clients et personnes. Le lire avant d'écrire.

## Principe

La mémoire de Claude est **alimentée** par le parcours, jamais utilisée comme source pour préremplir l'interview. Le suivi du parcours (voir `suivi.md`) reste la source opérationnelle des étapes 2 à 5.

## Répartition : un rôle par support

| Support | Contenu |
|---|---|
| Mémoire de Claude | Identité, fiche détaillée de chaque client ou projet, fiche de chaque personne clé, sujets suivis et tâches récurrentes, préférences de comportement stables |
| CLAUDE.md | Arborescence uniquement : rôle de chaque dossier, où ranger quoi, nommage, règles de production |
| Skill de style (étape 3) | Style d'écriture |
| Design System | Identité visuelle |
| Suivi du parcours | Page mémoire `/areas/firsthour.md` (ou `FirstHour.md` si la mémoire est refusée ou inactive), mis à jour à chaque étape : contexte, index court des clients, outils, cas d'usage, skills, tâches programmées, progression |

L'index court des clients dans le suivi est un doublon assumé : les étapes 3 à 5 en ont besoin sans relire la mémoire.

**Si la mémoire est inactive** (`MEMOIRE_ACTIVE = non`) : les mêmes fiches vont dans la section "Contexte" du CLAUDE.md (seul fichier lu à chaque conversation), et le dire en une phrase en clôture. Quand la mémoire sera activée, ces fiches pourront y être migrées.

## Écriture dans la mémoire

Uniquement si `MEMOIRE_ACTIVE = oui` et si la personne ne s'y est pas opposée. Un fichier par sujet :

- `/profile.md` : prénom, métier, employeur, ancienneté, ce qui reste vrai dans trois mois.
- `/areas/<client-ou-projet>.md` : contexte, rôle de la personne, état, échéances, contraintes, avec des liens `[[nom-de-la-personne]]`.
- `/people/<prenom-nom>.md` : relation avec la personne, entreprise, rôle, sujets communs, ton à adopter. L'autre appellation va dans `aliases`.
- `/topics/<sujet>.md` : sujets suivis, domaines de veille, tâches récurrentes et ce qui prend du temps, **tels que la personne les a énoncés**.
- `/preferences.md` : uniquement les consignes de comportement énoncées ("réponses courtes", "vouvoyer mes clients").

Le style d'écriture n'entre jamais en mémoire : il devient un skill à l'étape 3.

Format de chaque fichier : frontmatter (`name` = nom du fichier sans dossier ni extension, `description` sur une ligne de moins de 150 caractères qui nomme les clients ou personnes concernés, `sources: [chat]`, `aliases`), puis des lignes de contenu toutes préfixées `[stated]`. Rédiger en français.

Procédure :
- Si un fichier existe déjà pour le sujet, le lire uniquement pour obtenir le jeton `if_version` et ne pas écraser son contenu (mettre à jour une ligne avec `memory_str_replace`, ajouter avec `memory_append`). Sinon créer le fichier avec `memory_write` et `if_version: new`. Cette lecture est technique : elle n'influence ni les questions ni les réponses.
- Ne jamais créer de doublon : avant de créer une fiche personne ou client, vérifier la liste (`memory_list`) et les alias.
- Écrire d'abord les faits ordinaires, puis tout ce qui est limite dans une opération distincte, en dernier.
- Si une écriture est refusée ou échoue, le dire en une phrase, continuer, ne pas retenter en reformulant.
- Ne pas annoncer chaque sauvegarde : un récapitulatif en une phrase en clôture suffit.

## Ce qui n'entre jamais en mémoire

- Ce que la personne n'a pas dit ou confirmé : déductions de Claude (analyse de style tirée de ses textes), contenu brut d'e-mails, de réunions ou de recherches. Cela se retrouve en interrogeant les connecteurs.
- Santé, origine, religion, opinions politiques, situation financière détaillée, numéros d'identité ou de compte, traits de personnalité déduits, pour la personne comme pour les tiers. Omettre purement et simplement, sans placeholder.

## Garde-fous sur les personnes (valables pour la mémoire, le CLAUDE.md et le suivi)

Une fiche personne est une fiche de relation de travail, pas un dossier : prénom ou nom, entreprise, rôle, ce que cette personne fait avec celle qui configure Claude, ton à adopter, sujets de relation utiles (ex. "ne pas relancer avant le lundi"). Rien sur la vie privée, la santé, l'origine, les opinions, la situation financière ni la personnalité. Si la personne ne sait pas ou refuse de répondre, passer à la suite sans insister.

## Recherche des clients et des personnes dans les outils (B.4, et complément à l'étape 2)

Chercher d'abord, demander ensuite. En lecture seule, avec les connecteurs actifs :
- Granola : lister les réunions récentes (`list_meetings`), repérer les clients et les participants récurrents.
- Messagerie (Outlook, Gmail) : interlocuteurs externes les plus fréquents sur les 2 à 3 derniers mois.
- Agenda et Teams ou Slack : réunions récurrentes et canaux de projet.
- Dossier partagé (SharePoint, Drive) si pertinent.

Présenter 5 à 8 candidats au maximum, regroupés par client ou projet, et demander ce qui est juste, faux ou à ajouter. Seule la confirmation de la personne fait foi : ne jamais recopier du contenu d'e-mails ou de comptes rendus.

## Suivi du parcours et ligne d'origine

Le suivi du parcours (dont la ligne d'origine SmartView) est décrit dans `suivi.md`. En mode mémoire, il vit dans la page `/areas/firsthour.md` et suit les mêmes règles d'écriture que ci-dessus. Il est annoncé en une phrase à la personne, sans question ; elle peut s'y opposer, auquel cas le suivi passe en fichier.
