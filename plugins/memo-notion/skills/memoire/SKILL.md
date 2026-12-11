---
name: memoire
description: >
  Ce skill produit un récapitulatif des idées capturées sur les 7 derniers
  jours dans la base Notion « Idées capturées ». Le déclencher quand
  l'utilisateur dit « /memoire », « récap de mes idées de la semaine »,
  « résume mes idées des 7 derniers jours », « qu'est-ce que j'ai gardé cette
  semaine », « mes idées récentes », ou toute demande de synthèse / revue des
  idées récemment capturées. Fonctionne seul, SANS poser de question. Ne PAS
  utiliser pour capturer une nouvelle idée (skill memo) ni pour l'installation
  (skill memo-init).
metadata:
  version: "1.0.0"
---

# Memoire - Récap des 7 derniers jours

Restituer, de façon autonome, les idées capturées ces 7 derniers jours,
classées de la plus pertinente à la moins pertinente, chacune avec un lien vers
sa fiche. Lire `references/base-reference.md` pour la façon de retrouver la base
et la requête.

## Règle de fonctionnement

Ce skill est **entièrement autonome** : ne poser AUCUNE question. Déterminer
soi-même la fenêtre temporelle et le classement, puis présenter le résultat.

## Procédure

1. **Retrouver la base.** Par recherche (`notion-search` sur « Idées
   capturées »), récupérer l'ID de la data source de la base de l'utilisateur.
   Si aucune base n'est trouvée, le dire simplement et proposer de lancer
   `/memo-init` puis `/memo`.

2. **Calculer la fenêtre.** Obtenir la date du jour réelle, puis fixer la borne
   basse à (aujourd'hui - 7 jours).

3. **Interroger la base.** Avec `notion-query-data-sources` sur la data source
   trouvée, récupérer les fiches dont `Date de capture` est >= la borne basse.
   Pour chacune, récupérer : titre (Idee), date de capture, thèmes, l'URL de la
   page, et si besoin le début du corps de la fiche pour juger de l'intérêt.

4. **Classer par pertinence**, de la plus pertinente à la moins pertinente.
   Critères de pertinence, dans l'ordre :
   - richesse / portée de l'idée (jugée d'après le titre et le corps de la fiche) ;
   - à intérêt comparable, la plus récente d'abord.
   Appliquer ce classement au jugement, sans demander de précision.

5. **Présenter le récap** de manière lisible : une liste ordonnée où chaque
   entrée montre le titre de l'idée (en lien cliquable vers la fiche Notion),
   la date, les thèmes, et une ligne résumant l'intérêt. Ajouter une phrase
   d'introduction indiquant le nombre d'idées gardées sur la période.

6. **Cas « aucune idée »** : si rien n'a été capturé sur 7 jours, le dire
   simplement et proposer d'en capturer une (renvoyer vers `/memo`).

## Format de sortie

Privilégier une liste claire, chaque idée sur sa ligne avec son lien Notion.
Rester synthétique : l'objectif est une revue rapide, pas un rapport long.

## Référence

`references/base-reference.md` : comment retrouver la base et requêter la data
source.
