# Référence technique - base « Idées capturées »

Ce fichier est la source de vérité pour les trois skills du plugin. Le lire
avant toute opération Notion.

## Principe : chaque utilisateur a SA propre base

Ce plugin ne contient AUCUN identifiant de base en dur. Chaque utilisateur qui
installe le plugin possède sa propre base « Idées capturées » dans son propre
espace Notion. La base est créée (ou retrouvée) par le skill `memo-init`, qui
doit être lancé une fois avant d'utiliser `memo` ou `memoire`.

- Nom de la base : **Idées capturées**
- Comment la retrouver : recherche Notion (`notion-search`) sur le nom exact
  « Idées capturées », puis on utilise l'ID de la data source (collection) de
  cette base pour lire et écrire les fiches.

> Ne jamais supposer qu'une base existe déjà avec un ID connu. Toujours la
> retrouver par recherche dans l'espace de l'utilisateur courant. Si aucune base
> n'est trouvée, inviter l'utilisateur à lancer `/memo-init`.

## Schéma des fiches (volontairement simple : 3 colonnes)

RÈGLE IMPORTANTE SUR LES ACCENTS : les NOMS de colonnes Notion sont SANS accent
(pour que l'écriture fonctionne du premier coup, sans erreur de correspondance).
En revanche, tout le CONTENU écrit dans les fiches (le titre de l'idée, le corps
de la fiche, les valeurs de thèmes, les messages à l'utilisateur) est écrit
avec des accents parfaits, en bon français.

| Colonne Notion (sans accent) | Type          | Clé pour écrire                | Contenu (avec accents) |
| ---------------------------- | ------------- | ------------------------------ | ---------------------- |
| Idee                         | title         | `Idee`                         | titre court et accentué de l'idée |
| Date de capture              | date          | `date:Date de capture:start`   | `AAAA-MM-JJ` (date du jour) |
| Themes                       | multi-select  | `Themes`                       | tableau JSON, ex : `["Produit", "IA"]` |

Le reste (le développement de l'idée, pourquoi elle est intéressante, la
formulation d'origine si elle compte) va dans le CORPS de la page, pas dans des
colonnes séparées. On supprime donc volontairement : Statut, Source / Contexte,
Intérêt de l'idée et Verbatim fidèle comme colonnes.

Thèmes suggérés : Produit, Stratégie, IA, Marketing, Perso, Process. En créer un
nouveau au besoin (le multi-select accepte de nouvelles valeurs).

## Retrouver la data source de la base (au début de chaque opération)

1. `notion-search` sur « Idées capturées ».
2. Récupérer, dans le résultat, l'ID de la data source (collection) de la base.
3. Utiliser cet ID comme parent pour créer des fiches et comme cible pour les
   requêtes. Si la recherche ne renvoie rien, la base n'existe pas encore :
   demander à l'utilisateur de lancer `/memo-init`.

## Recette pour créer une fiche (outil notion-create-pages)

Parent = la data source de la base (pas la page de la base) :
`parent = {"data_source_id": "<id-trouvé-par-recherche>"}`

Exemple de page (noms de colonnes sans accent, contenu accentué) :

```json
{
  "properties": {
    "Idee": "Capturer les idées sans friction",
    "date:Date de capture:start": "2026-06-29",
    "Themes": "[\"Produit\", \"IA\"]"
  },
  "content": "## L'idée\n\nLe détail de l'idée, écrit en bon français avec accents.\n\n## Pourquoi c'est intéressant\n\nCe qui rend cette idée utile.\n\n> La formulation d'origine, gardée mot pour mot entre guillemets si elle compte."
}
```

Pièges connus :
- La propriété Date **doit** utiliser la clé étendue `date:Date de capture:start`
  (et non `Date de capture`), sinon erreur de validation.
- Themes est une chaîne contenant un tableau JSON, pas un tableau brut.
- Les noms de colonnes (`Idee`, `Themes`) sont sans accent : ne pas les
  accentuer, sinon l'écriture échoue. Le contenu, lui, est toujours accentué.

## Recette pour interroger les fiches (outil notion-query-data-sources)

Interroger la data source de la base en filtrant sur `Date de capture` >=
(aujourd'hui - 7 jours). Récupérer pour chaque fiche : titre (Idee), date,
thèmes, et l'URL de la page pour le lien. Le reste du détail est dans le corps
de la page.
