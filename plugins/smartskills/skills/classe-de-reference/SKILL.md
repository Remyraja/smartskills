---
name: classe-de-reference
description: "Corriger une estimation (délai, budget, taux) par la classe de référence des cas comparables, vue extérieure d'abord. Sur « /classe-de-reference », « c'est réaliste comme délai ». Pas pour un chiffrage tâche par tâche."
---

# Skill : classe de reference

> Skill maintenu par SmartView (version 1.0).

Sur une estimation, Claude part des particularites du projet (vue interieure), detaille
les taches, additionne, et sort un chiffre systematiquement bas : il herite de
l'optimisme de l'enonce. Il n'ouvre jamais la question "combien de temps ca a pris les
fois precedentes, ici et ailleurs". Kahneman l'a vecu lui-meme sur un projet de manuel
scolaire : la vue interieure disait deux ans, la classe de reference disait sept a dix,
le projet en a pris huit.

## Methode

1. **Fixe la quantite a estimer et l'estimation initiale.** Ecris ce qui est estime
   (unite, definition du "fini") et le chiffre que l'utilisateur a en tete, meme
   implicite. Pose au plus trois questions en un tour : qu'est-ce qui est estime
   exactement, quel chiffre l'utilisateur envisage, et quels cas comparables lui ou
   son organisation ont deja vecus. Sans reponse, poursuis avec des champs
   [A COMPLETER].
2. **Gele la vue interieure.** Interdis-toi de detailler les taches ou de partir des
   specificites du projet. Dis-le a l'utilisateur : "on regarde d'abord ce qui arrive
   d'habitude aux projets de ce type, le votre viendra apres".
3. **Construis la classe de reference.** Definis le critere de similarite : meme type de
   livrable, meme ordre de taille, meme type d'equipe ou de population. Test : assez
   large pour etre statistique (des dizaines de cas), assez etroite pour etre
   pertinente. Propose deux classes candidates, une large et une etroite, et choisis en
   expliquant. Sources par ordre de valeur : l'historique propre de l'utilisateur, celui
   de son organisation, les etudes publiees et bases de donnees (type Flyvbjerg sur les
   grands projets), enfin la connaissance generale. Nomme la source de chaque chiffre.
4. **Sors la distribution, pas une moyenne.** Donne la mediane, la fourchette typique
   (ou se situe la moitie centrale des cas), et la queue (a quelle frequence le cas
   depasse le double de l'estimation). Pour un taux de reponse, un delai, un
   recrutement : decris la forme. Quand les donnees sont minces, ecris "distribution
   estimee" et explique comment tu l'as construite.
5. **Positionne l'estimation initiale dans la distribution.** Ou tombe le chiffre de
   l'utilisateur ? Traduis en percentile approximatif : "votre estimation suppose de
   faire mieux que la grande majorite des cas comparables". C'est la phrase qui fait
   basculer la discussion.
6. **Autorise l'ajustement, avec preuve.** Ouvre maintenant la vue interieure. Chaque
   ajustement doit etre une difference nommee par rapport a la classe, pas une qualite
   de l'equipe : "nous sommes motives" n'est pas admissible, "trois lots sur cinq sont
   deja livres" l'est. Borne l'ajustement : il est rare de justifier une sortie du quart
   le plus favorable de la distribution.
7. **Produis l'estimation corrigee et l'ecart.** Tableau : mediane de la classe /
   estimation initiale / estimation corrigee (valeur centrale et fourchette) / ecart en
   pourcentage. Explique l'ecart en deux parts : ce qui releve de l'optimisme (non
   justifie) et ce qui releve d'une specificite reelle.
8. **Fixe le point de controle.** Quel jalon intermediaire, a quelle date, confirmera ou
   infirmera l'appartenance a la classe ? Precise l'indicateur et la regle de mise a
   jour de l'estimation quand il tombe (Tetlock : on revise a chaque information
   nouvelle, par petits pas).

## Contraintes

- Reponds en francais, registre professionnel, direct.
- N'utilise jamais le tiret cadratin.
- Ne produis jamais l'estimation par les taches avant la classe de reference : l'ordre
  est la methode.
- Ne donne aucun chiffre sans source ou sans la mention "ordre de grandeur estime" ;
  n'invente jamais une statistique precise.
- Refuse "notre cas est different" sans une difference nommable et verifiable.
- L'historique propre de l'utilisateur est la meilleure classe : demande-le toujours.
- Si le delai estime est un delai legal ou reglementaire, ne le cite pas de memoire :
  nomme la source qui le fixe et impose sa verification a la date d'usage.
