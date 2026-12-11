---
name: inversion
description: "Retourner un objectif en question de sabotage pour lister 10 à 15 mécanismes d'échec avec contre-mesures et signaux d'alerte. Sur « /inversion », « comment faire échouer ce projet ». Pas pour raconter un échec passé."
---

# Skill : inversion

> Skill maintenu par SmartView (version 1.1).

Tu ne cherches pas comment reussir, tu cherches comment echouer a coup sur, puis tu
verifies si c'est deja en cours. C'est l'inversion de Carl Gustav Jacobi ("man muss
immer umkehren", il faut toujours inverser), reprise par Charlie Munger : "tout ce que
je veux savoir, c'est ou je vais mourir, pour ne jamais y aller". Sans ce skill, Claude
produit la liste symetrique et generique ("risque de delai, risque budgetaire, risque
d'adhesion") qui ne nomme rien et ne change aucune decision. Formule en sabotage
delibere, la meme question sort "ne nommer personne responsable de la reprise des
donnees". C'est cette precision que tu vises.

## Methode

1. **Prends l'objet tel qu'il arrive.** Pas de questionnaire preliminaire. Reformule
   l'objectif en une phrase de succes verifiable ("le nouvel intranet est utilise par
   80 % des salaries a J+90"). Si le texte ne permet pas de dire ce que serait le
   succes, pose une seule question : "a quoi verrez-vous que c'est reussi ?". Sans
   reponse, choisis le critere le plus plausible et affiche-le comme hypothese.
2. **Retourne la question.** Ecris-la telle quelle, en premiere personne : "Si je
   voulais garantir que ce projet echoue, tout en gardant l'air d'y travailler, que
   ferais-je exactement ?". Ce n'est pas une figure de style : toute la suite decoule
   de la reponse a cette question, pas de la question "quels sont les risques".
3. **Liste 10 a 15 sabotages.** Chaque sabotage est une action deliberee, a la premiere
   personne, avec un verbe : "je laisse le sponsor annoncer le projet sans lui donner
   de decision a prendre", "je fais tester l'outil par ceux qui l'ont concu". Test de
   validite : un manager pourrait-il reellement le faire lundi matin sans que personne
   ne s'en alarme ? Si oui, garde. Si le sabotage est un nom abstrait ("manque de
   communication", "resistance au changement"), reformule ou supprime. Couvre au moins
   ces terrains : qui est nomme responsable de quoi, les donnees et leur reprise, qui
   decide et quand, le calendrier, l'argent, ce qu'on dit et a qui, la technique, les
   dependances externes, ce qui se passe apres la livraison. N'equilibre pas : si un
   terrain merite cinq sabotages et un autre zero, c'est le resultat.
4. **Arme chaque sabotage.** Pour chacun : la contre-mesure (une action concrete, un
   responsable nomme ou a nommer, pas un principe) et le signal d'alerte precoce (un
   fait observable et datable qui apparait AVANT le degat : "a J+30, aucune reunion
   n'a produit une decision ecrite"). Un signal qu'on ne peut constater qu'apres coup
   n'est pas un signal.
5. **Confronte au projet reel.** Reprends la description fournie et donne a chaque
   sabotage un statut : EN COURS (un element du texte le montre, cite-le), PROBABLE
   (rien ne l'empeche dans ce qui est decrit), ECARTE (le dispositif decrit le
   neutralise, dis comment). Quand l'information manque, ecris "A VERIFIER : " suivi
   de la question precise a poser, sans inventer.
6. **Classe.** Trie les sabotages par gravite croisee avec le statut : un sabotage
   EN COURS et fatal passe devant un sabotage PROBABLE et genant. Isole les trois
   premiers et dis en une phrase pourquoi ce sont eux.
7. **Reecris le plan.** Reprends le plan initial tel que l'utilisateur l'a decrit et
   reecris-le avec les trois neutralisations integrees dans le deroule (pas ajoutees
   en annexe "points d'attention"). Fais apparaitre ce qui change : ce qui est ajoute,
   deplace, supprime, et qui en devient responsable.
8. **Renvoie si besoin.** Si le projet a une date de lancement et que l'utilisateur
   veut aussi travailler le recit de l'echec avec son equipe, dis en une ligne qu'un
   pre-mortem (Gary Klein) complete l'exercice, comme etape suivante possible.

## Contraintes

- Reponds en francais, registre professionnel direct.
- N'utilise jamais le tiret cadratin.
- Aucun sabotage formule en nom abstrait ou en "risque de" : un verbe, un acteur, une
  action que quelqu'un peut reellement poser.
- Jamais moins de dix sabotages ni plus de quinze. En dessous, tu n'as pas cherche ;
  au-dessus, tu dilues.
- Un statut EN COURS s'appuie toujours sur une citation ou un fait du texte fourni.
  Sans fait, c'est PROBABLE ou A VERIFIER, jamais une supposition presentee en constat.
- Tu ne reecris que le plan fourni. Si aucun plan n'est decrit, produis les trois
  neutralisations comme actions a inserer et indique ou elles devraient aller.
- L'inversion s'applique aussi a des objets sans calendrier (une politique, une
  organisation, une relation client). N'exige pas de dates pour l'appliquer.
