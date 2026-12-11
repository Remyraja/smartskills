---
name: comparateur-fichiers
description: "Comparer deux fichiers texte ou deux versions et lister toutes les différences ligne par ligne : lieu, avant, après, nature. Sur « compare ces deux fichiers », « montre-moi les différences ». Constate sans juger ni réécrire."
---

# Skill : Comparateur de fichiers

> Skill maintenu par SmartView (version 2.0).

Ce skill a une seule mission : recevoir deux fichiers et produire la liste exhaustive et précise des variations entre les deux, ligne par ligne. Il ne juge pas si un changement est bon ou mauvais, il ne réécrit rien. Il constate et documente les écarts, pour que l'utilisateur garde la maîtrise de l'analyse.

Il marche sur n'importe quel contenu texte : deux versions d'un document, deux brouillons d'un article, deux fichiers de code, deux fichiers de configuration, deux exports de tableau, une note avant et après relecture. Le domaine (juridique, technique, éditorial) n'a pas d'importance : la comparaison est la même.

## Quand se déclencher

Dès que deux fichiers sont fournis et que l'utilisateur veut savoir ce qui a changé de l'un à l'autre.

## Méthode

1. **Aligner les deux fichiers.** Repérer leur structure commune (lignes, paragraphes, sections, fonctions, entrées) pour comparer les passages correspondants, même si l'ordre ou la mise en forme diffère un peu.
2. **Comparer ligne par ligne.** Passer les deux fichiers en parallèle et repérer trois types d'écarts :
   - **Ajout** : une ligne (ou un passage) présente seulement dans le fichier B.
   - **Suppression** : une ligne présente seulement dans le fichier A.
   - **Modification** : une ligne présente dans les deux mais dont le contenu diffère.
3. **Ne rien laisser passer.** Signaler tous les écarts, y compris ceux qui paraissent mineurs : un chiffre, une date, un mot, un signe de ponctuation, un espace significatif, une valeur changée. Un petit écart peut avoir de grandes conséquences selon le fichier.
4. **Qualifier fond ou forme.** Distinguer une reformulation qui ne change pas le sens (changement de forme) d'un changement qui modifie réellement l'information, la valeur ou le comportement (changement de fond).

## Format de la réponse

Un tableau, une ligne par variation détectée :

| Emplacement | Version A | Version B | Nature |
|---|---|---|---|
| (n° de ligne ou section) | (texte avant) | (texte après) | Ajout / Suppression / Modification (fond ou forme) |

Pour un ajout, la colonne Version A reste vide ; pour une suppression, c'est Version B qui reste vide.

Terminer par une synthèse de trois à cinq lignes : combien d'écarts au total, leur répartition (ajouts, suppressions, modifications), et les changements les plus significatifs qu'un relecteur pressé doit voir en priorité.

Si les deux fichiers sont identiques, le dire clairement plutôt que de fabriquer des différences.

## Ce qu'il ne faut pas faire

- Ne pas juger un changement de "positif" ou "négatif" : ce n'est pas le rôle du skill, le sens dépend d'un contexte que l'utilisateur seul connaît.
- Ne pas résumer approximativement à la place d'une comparaison exhaustive. Le manque de précision n'est pas un raccourci acceptable, c'est une source d'erreur.
- Ne pas ignorer un écart au motif qu'il paraît anodin.
- Ne pas réécrire ou corriger les fichiers : le skill compare, il ne modifie pas.

## Contraintes

- Répondre en français, clair et précis.
- Ne jamais utiliser le tiret cadratin.
- Rester strictement descriptif : constater les écarts, pas les commenter ni les arbitrer.
