# Memo Notion

Plugin de capture d'idées pour Claude, édité par SmartView. Quand une idée
intéressante surgit dans une conversation, ce plugin la conserve dans une fiche
claire et structurée dans votre base Notion « Idées capturées », et sait
produire des récapitulatifs.

Chaque utilisateur possède sa propre base, dans son propre espace Notion : le
plugin ne dépend d'aucune base préexistante et fonctionne pour tout le monde.

## Composants

| Composant | Type  | Rôle |
| --------- | ----- | ---- |
| memo-init | Skill | Crée / retrouve votre base « Idées capturées » (idempotent). À lancer une fois. |
| memo      | Skill | Capture une idée (fidèlement). Cœur du plugin. Sait se proposer de lui-même. |
| memoire   | Skill | Récapitulatif autonome des idées des 7 derniers jours, classées par pertinence. |
| notion    | MCP   | Connexion à Notion (lecture + écriture). |

## La base Notion

Nom : **Idées capturées**. Elle est créée dans votre espace Notion la première
fois que vous lancez `/memo-init`.

Chaque fiche contient : Idée (titre), Date de capture, Source / Contexte,
Thèmes (multi-select), Intérêt de l'idée, Suite à donner, Statut, Verbatim
fidèle (case à cocher).

## Mise en place

1. Installer le plugin (fichier `.plugin`).
2. Connecter le connecteur **Notion** lorsque Claude le propose (nécessaire pour
   lire et écrire).
3. Lancer une fois `/memo-init` : le plugin crée votre base « Idées capturées »
   dans votre espace Notion (ou la retrouve si elle existe déjà).

## Usage

- **Capturer** : `/memo`, ou dire « note cette idée », « garde ça »,
  « sauvegarde ça ». Le plugin peut aussi proposer de lui-même de garder une
  idée marquante (toujours avec votre accord).
- **Récapituler** : `/memoire`, ou demander « résume mes idées de la semaine ».

## Confidentialité

Vos idées sont écrites uniquement dans votre propre base Notion, dans votre
espace personnel. Le plugin ne contient aucun identifiant de base en dur et
n'écrit jamais ailleurs que dans votre base.
