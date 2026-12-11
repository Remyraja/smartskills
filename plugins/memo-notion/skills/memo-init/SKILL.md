---
name: memo-init
description: >
  Ce skill initialise le plugin Memo en s'assurant que la base Notion
  « Idées capturées » existe dans l'espace Notion de l'utilisateur. L'utiliser
  UNIQUEMENT pour la mise en place : quand l'utilisateur dit « initialise le
  plugin memo », « /memo-init », « configure ma base d'idées », « setup memo »,
  « prépare Notion pour mes idées », ou lors de la toute première utilisation du
  plugin. Si la base existe déjà, ne PAS la recréer : la retrouver et le
  confirmer. Ne PAS déclencher pour capturer une idée (skill memo) ni pour faire
  un récapitulatif (skill memoire).
metadata:
  version: "1.0.0"
---

# Memo - Initialiser

Mettre en place (une seule fois) la base Notion « Idées capturées » qui sert de
coffre à idées pour les skills `memo` et `memoire`. Cette base est créée dans
l'espace Notion de l'utilisateur courant : le plugin ne dépend d'aucune base
préexistante.

## Quand agir

Déclencher seulement pour l'installation / la configuration. Ne jamais capturer
d'idée ni produire de récapitulatif ici.

## Procédure

1. **Vérifier que Notion est connecté.** Tenter un `fetch` sur l'identité
   (`id: "self"`). En cas d'échec, dire à l'utilisateur que Notion n'est pas
   connecté et l'inviter à connecter le connecteur Notion, puis s'arrêter.

2. **Chercher la base existante AVANT de créer quoi que ce soit.** Faire une
   `notion-search` sur « Idées capturées ». Si une base du même nom apparaît
   dans l'espace de l'utilisateur, la considérer comme la base du plugin :
   ne rien créer, noter simplement son existence.

3. **Si et seulement si aucune base n'existe**, en créer une avec
   `notion-create-database` (parent : racine du workspace de l'utilisateur)
   selon le schéma décrit dans `references/base-reference.md`. La base est
   volontairement simple : **3 colonnes seulement**, dont les noms sont sans
   accent (`Idee` en titre, `Date de capture`, `Themes` en multi-select). Tout
   le détail des idées vivra dans le corps des fiches, pas dans des colonnes.

4. **Confirmer simplement** à l'utilisateur, en une ou deux phrases, l'état
   final : base trouvée (et son lien) ou base créée (et son lien). Ne pas
   exposer les détails techniques (IDs, schéma) sauf demande.

## Idempotence

Ce skill ne doit JAMAIS créer un doublon. En cas de doute sur l'existence de la
base, privilégier la recherche et demander confirmation à l'utilisateur plutôt
que de créer une seconde base.

## Référence

Voir `references/base-reference.md` (partagé avec les skills memo et memoire)
pour le schéma complet et la façon de retrouver la base par recherche.
