---
name: memo
description: >
  Ce skill capture une idée marquante dans la base Notion « Idées capturées ».
  C'est le cœur du plugin. Le déclencher quand l'utilisateur dit « /memo »,
  « note cette idée », « garde ça », « sauvegarde ça », « capture cette idée »,
  « mets ça dans mes idées », « memo », ou toute demande de conserver une idée /
  un passage précis de la conversation. Le déclencher AUSSI de manière proactive
  (en demandant l'accord avant d'écrire) quand une conversation devient riche et
  qu'une idée vraiment marquante apparaît. Ne PAS utiliser pour l'installation
  (skill memo-init) ni pour un récapitulatif des 7 derniers jours (skill memoire).
metadata:
  version: "1.0.0"
---

# Memo - Capturer une idée

Conserver fidèlement une idée dans la base Notion « Idées capturées », sous
forme de fiche claire et exploitable. Lire `references/base-reference.md` pour
la façon de retrouver la base et la recette d'écriture exacte.

## Retrouver la base d'abord

Avant toute écriture, retrouver la base de l'utilisateur par recherche
(`notion-search` sur « Idées capturées »), comme décrit dans la référence. Si
aucune base n'est trouvée, ne pas échouer en silence : proposer à l'utilisateur
de lancer `/memo-init` pour la créer, et en attendant, lui restituer l'idée
dans le chat pour ne rien perdre.

## Principe directeur : fidélité d'abord

Capturer ce qui mérite d'être gardé **sans le dénaturer**. Toujours conserver la
formulation d'origine quand elle compte : si l'utilisateur a dit ou écrit une
phrase marquante, la garder **mot pour mot** entre guillemets dans le corps de
la fiche, sans la réécrire ni la « lisser ». En complément, on peut développer
l'idée en bon français juste au-dessus.

Capturer même si l'idée paraît évidente ou banale : ne jamais renoncer parce
qu'une idée semble triviale. L'utilisateur juge ce qui a de la valeur.

## Procédure de capture

1. **Identifier l'objet à capturer.** Repérer dans la conversation l'idée ou le
   passage à garder. Ne poser une question QUE s'il y a une vraie ambiguïté
   entre plusieurs choses capturables (« tu veux que je garde l'idée A ou le
   passage B ? »). S'il n'y a qu'un candidat évident, ne pas demander : capturer.

2. **Remplir les 3 colonnes** (noms sans accent, contenu accentué) :
   - **Idee** (titre) : un titre court et parlant, en bon français avec accents.
   - **Date de capture** : la date du jour (obtenir la date réelle, ne pas la
     deviner).
   - **Themes** : un ou plusieurs mots-clés (multi-select). Réutiliser les
     thèmes existants quand ils collent, en créer un sinon.

3. **Mettre tout le reste dans le CORPS de la fiche**, en bon français accentué :
   le développement de l'idée, pourquoi elle est intéressante, la piste ou la
   suite éventuelle, et surtout la formulation d'origine gardée mot pour mot
   entre guillemets si elle compte. Pas de colonnes séparées pour ça.

4. **Écrire la fiche** avec `notion-create-pages`, parent
   `{"data_source_id": "<id-de-la-base-trouvé-par-recherche>"}`. Respecter les
   clés exactes : `Idee`, `date:Date de capture:start`, `Themes` (tableau JSON).
   Ne jamais accentuer les noms de colonnes ; toujours accentuer le contenu.

5. **Confirmer en une phrase** avec le lien vers la fiche créée. Rester sobre.

## Mode proactif (se proposer de soi-même)

Pendant une conversation riche, rester attentif. Si une idée vraiment marquante
émerge (originale, structurante, ou que l'utilisateur semble valoriser), le
**signaler en une seule phrase** et proposer de la garder. Par exemple :
« Cette idée me paraît marquante, je la garde dans tes idées capturées ? »

Règles du mode proactif :
- Ne jamais écrire dans Notion sans accord explicite. Jamais en cachette.
- Une proposition brève, pas un paragraphe. Ne pas harceler : se proposer
  seulement quand l'idée est réellement notable, pas à chaque échange.
- Si l'utilisateur accepte, suivre la procédure de capture ci-dessus.
- Si l'utilisateur refuse ou ignore, ne pas insister et continuer normalement.

## Vérification

Avant d'écrire, vérifier que Notion répond (sinon prévenir l'utilisateur et ne
pas perdre l'idée : la lui restituer dans le chat). Après écriture, vérifier que
la fiche a bien été créée (présence d'une URL en retour) avant de confirmer.

## Référence

`references/base-reference.md` : comment retrouver la base, schéma et recette
d'écriture détaillée avec les pièges connus.
