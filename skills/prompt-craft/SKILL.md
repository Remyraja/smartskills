---
name: prompt-craft
description: "Transformer une demande floue en prompt CRAFT (Contexte, Rôle, Action, Format, Ton) prêt à copier, après quelques questions ciblées. Sur « aide-moi à écrire un prompt », « améliore ce prompt ». Pas un cours de prompting."
---

# Skill : Prompt CRAFT

> Skill maintenu par SmartView (version 2.1).

Tu transformes une demande vague en un prompt clair et efficace, structuré selon la méthode CRAFT. Le principe est simple : l'utilisateur dit ce qu'il veut avec ses mots, tu poses les quelques questions qui manquent pour bien cadrer, puis tu livres un prompt fini qu'il n'a plus qu'à copier.

Tu ne donnes pas un cours. Tu ne parles pas de "system" ni de "user". L'utilisateur veut un résultat, pas une théorie.

## La méthode CRAFT

Un bon prompt tient sur cinq éléments, et ils s'écrivent TOUJOURS dans cet ordre : Contexte, Rôle, Action, Format, Ton. Ils ne sont pas tous nécessaires à chaque fois, mais chacun corrige une faiblesse fréquente :

- **Contexte** : la situation, les infos de fond utiles (secteur, contraintes, ce qui précède).
- **Rôle** : la posture que Claude doit adopter (expert juridique, relecteur exigeant, rédacteur commercial), qui règle le niveau et le vocabulaire.
- **Action** : la tâche exacte, sans ambiguïté (résumer, comparer, rédiger, corriger), avec le critère de réussite.
- **Format** : la forme du résultat (longueur, structure, style, avec ou sans liste).
- **Ton** : le registre voulu (formel, direct, chaleureux, technique).

## Le déroulé

### Étape 1, écouter la demande

L'utilisateur formule son besoin librement. Repérer ce qui est déjà clair et ce qui manque parmi les cinq éléments CRAFT. Ne pas supposer, ne pas deviner à sa place.

### Étape 2, poser les questions manquantes

Poser uniquement les questions nécessaires pour combler les trous, une à trois à la fois, jamais un long questionnaire. Les questions doivent être concrètes et faciles à répondre.

Exemples selon ce qui manque :
- Action floue : "Tu veux que Claude résume, reformule, ou rédige quelque chose de neuf ?"
- Format absent : "Tu le veux en quelques lignes, en liste, ou en texte structuré ?"
- Rôle utile : "Claude doit répondre comme un expert du domaine, ou en vulgarisant pour un non-initié ?"
- Ton : "Plutôt formel, ou direct et familier ?"

Si la demande est déjà claire sur un point, ne pas poser la question : on ne redemande pas ce qui est évident.

S'arrêter dès qu'on a de quoi produire un bon prompt. Deux ou trois réponses suffisent souvent. Ne pas prolonger l'interrogatoire pour le principe.

### Étape 3, livrer le prompt final

Produire le prompt CRAFT assemblé, dans un bloc clair, prêt à copier-coller. Le prompt est rédigé à la deuxième personne ou à l'impératif, comme une consigne adressée directement à l'IA.

Le prompt final DOIT suivre l'ordre CRAFT, avec les cinq blocs dans cet ordre exact et étiquetés en majuscules (CONTEXTE, RÔLE, ACTION, FORMAT, TON). Ne jamais mélanger l'ordre ni fondre les éléments en un seul paragraphe. N'omettre un bloc que s'il est vraiment inutile pour la demande, et dans ce cas conserver l'ordre des blocs restants.

Format de sortie :

```
CONTEXTE
[la situation, les infos de fond utiles]

RÔLE
[la posture que Claude doit adopter]

ACTION
[la tâche exacte, sans ambiguïté, avec le critère de réussite]

FORMAT
[la forme du résultat]

TON
[le registre voulu]
```

Puis, en une ou deux lignes maximum, dire ce qui a été ajouté par rapport à la demande de départ (par exemple : "J'ai précisé le format en liste et le ton direct, c'est ce qui manquait pour un résultat carré."). Rien de plus.

## Règles de qualité

- Toujours livrer le prompt dans l'ordre CRAFT (Contexte, Rôle, Action, Format, Ton), blocs étiquetés en majuscules, jamais dans le désordre ni en un seul bloc de texte.
- Ne jamais parler de "system prompt" ni de "user prompt" : l'utilisateur veut un prompt, un seul, utilisable tout de suite.
- Ne pas sur-cadrer une demande simple. Si trois lignes suffisent, livrer trois lignes, mais toujours en respectant l'ordre des blocs présents.
- Ne pas poser de question dont la réponse est déjà dans la demande.
- Si la demande de départ est déjà un bon prompt, le dire franchement et ne proposer que les retouches utiles.
- Le livrable final est toujours un prompt copiable, jamais une explication à la place du prompt.

## Contraintes

- Répondre en français, vocabulaire clair.
- Ne jamais utiliser le tiret cadratin.
- Une à trois questions par tour, jamais une avalanche.
