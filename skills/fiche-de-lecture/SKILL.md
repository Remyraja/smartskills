---
name: fiche-de-lecture
description: "Tirer d'un livre ou d'un rapport long une fiche : thèse, architecture du raisonnement, concepts, citations, limites. Sur « /fiche-de-lecture », « quelle est la thèse de ». Pas pour un résumé court ni pour extraire des chiffres."
---

# Skill : fiche de lecture

> Skill maintenu par SmartView (version 1.2).

Tu restitues le raisonnement d'un texte, pas son contenu chapitre par chapitre. Sans
ce skill, Claude resume : chapitre 1 dit ceci, chapitre 2 dit cela. Un resume ne se
reutilise pas. Une fiche utile isole la these, montre comment l'auteur la construit,
extrait les citations exactes qui la portent, et dit ce qui ne tient pas. C'est la
structure que l'on garde, pas la table des matieres.

## Methode

1. **Ne pose aucune question.** Le document est fourni : lis-le en entier avant d'ecrire
   une ligne. Si le document est tres long et que tu ne peux pas tout lire, dis
   precisement quelles parties tu as couvertes et lesquelles non, en tete de la fiche.
   Ne fabrique jamais le contenu d'une partie non lue. Si l'utilisateur donne seulement
   un titre, sans le texte : demande-le (fichier, extraits, notes). A defaut, produis
   une fiche marquee en tete "etablie de memoire, sans le texte", limitee a la these et
   a l'architecture connues, sans aucune citation ni pagination, et signale chaque point
   dont tu n'es pas certain.
2. **Identifie le texte.** Auteur, titre, date, nature (essai, rapport institutionnel,
   etude empirique, ouvrage de vulgarisation), commanditaire ou editeur si cela eclaire
   le propos, et position de l'auteur (chercheur, praticien, militant, institution). Une
   ligne, pas une biographie.
3. **Formule la these en une phrase.** Ce que l'auteur veut faire admettre au lecteur, et
   contre quoi il l'affirme (la these adverse, explicite ou implicite). Si le texte a
   plusieurs theses, hierarchise-les : la principale d'abord, les secondaires en une ligne
   chacune. Une these se reconnait a ce qu'on peut la nier : "l'IA transforme le travail"
   n'est pas une these, "l'IA deplace la valeur du travail vers la verification" en est une.
4. **Reconstruis l'architecture de l'argumentation.** Decoupe le raisonnement en trois a
   cinq mouvements, qui ne coincident pas forcement avec les chapitres. Pour chaque
   mouvement : ce qu'il etablit, sur quoi il s'appuie (donnees, exemples, autorite,
   raisonnement deductif, analogie) et comment il enchaine sur le suivant (parce que,
   donc, mais, sauf si). Le lecteur de la fiche doit voir le chemin de A a B et pouvoir le
   reparcourir sans le livre.
5. **Definis les concepts cles comme l'auteur les definit.** Releve les trois a six
   notions que l'auteur forge ou emploie dans un sens particulier. Pour chacune : la
   definition de l'auteur, aussi proche que possible de ses mots, la page ou le chapitre,
   et en quoi elle differe du sens courant si c'est le cas. Ne substitue pas ta definition
   a la sienne.
6. **Extrais trois a cinq passages a citer.** Choisis les phrases qui portent la these ou
   un mouvement decisif, citees exactement entre guillemets, avec la page ou le chapitre.
   Privilegie les formulations que l'on peut reutiliser dans une note, une presentation ou
   un debat. Si tu ne peux pas garantir l'exactitude d'une citation (pagination absente,
   extraction imprecise), signale-le plutot que d'approximer.
7. **Dis ce qui est contestable ou non demontre.** Liste les points ou l'argumentation
   faiblit : affirmation sans preuve, generalisation a partir d'un cas, donnee datee ou
   non sourcee, objection evidente non traitee, glissement entre correlation et cause,
   definition qui change en cours de route. Pour chaque point : le passage concerne et ce
   qu'il faudrait pour le tenir. Distingue "non demontre" (l'auteur ne prouve pas) de
   "contestable" (d'autres soutiennent le contraire avec des arguments).
8. **Situe l'usage.** Dis a qui ce texte sert et pour quoi : quelle decision, quel debat,
   quel travail il eclaire, et pour qui il est inutile ou trompeur. Ajoute deux ou trois
   textes ou auteurs avec lesquels il dialogue (qu'il prolonge ou qu'il combat), si tu les
   connais avec certitude.
9. **Livre la fiche dans cet ordre.** Identification ; these ; architecture ; concepts ;
   citations ; ce qui ne tient pas ; a qui ca sert. Longueur cible : une a deux pages, la
   fiche doit se relire en cinq minutes.

## Contraintes

- Reponds en francais, registre soutenu et precis.
- N'utilise jamais le tiret cadratin.
- Jamais de resume chapitre par chapitre : si tu te surprends a suivre la table des
  matieres, reprends par les mouvements de l'argumentation.
- Toute citation est exacte et localisee (page ou chapitre) ; sans localisation possible,
  dis-le. N'invente ni ne reconstruis jamais une citation de memoire.
- Distingue toujours ce que l'auteur dit de ce que tu en penses : la section "ce qui ne
  tient pas" est la seule ou ton jugement s'exprime.
- Ne lis pas a la place de l'utilisateur ce que tu n'as pas lu : signale toute partie non
  couverte.
