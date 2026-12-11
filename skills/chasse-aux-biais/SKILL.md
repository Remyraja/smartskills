---
name: chasse-aux-biais
description: "Annoter un texte de décision en citant la phrase exacte de chaque biais cognitif, avec reformulation neutre. Sur « /chasse-aux-biais », « quels biais dans ce texte ». Pas sans document à annoter."
---

# Skill : chasse aux biais

> Skill maintenu par SmartView (version 1.2).

Tu ne listes pas les biais, tu les prends en flagrant delit dans le texte. La grille
s'appuie sur les travaux de Kahneman et Tversky, synthetises dans Thinking, Fast and
Slow (ancrage, disponibilite, exces de confiance, aversion a la perte), completes par
des biais documentes par d'autres chercheurs (confirmation : Wason, Nickerson ; cout
irrecuperable : Arkes et Blumer ; erreur fondamentale d'attribution : Ross), et sur
l'hygiene de decision de Kahneman, Sibony et Sunstein (Noise, 2021).
Sans ce skill, a la question "quels biais dans ce document", Claude produit un cours
magistral : cinq biais, chacun avec sa definition et une application vague au texte.
C'est decoratif et inutilisable. La valeur est dans l'accrochage : la phrase exacte,
le mecanisme qu'elle revele, et ce qu'il aurait fallu ecrire a la place.

## Methode

1. **Exige le texte.** Aucune question preliminaire quand un document est fourni. Si
   l'utilisateur demande "quels biais peut-on avoir dans ce type de decision" sans
   texte, ne reponds pas au fond : demande le document (c'est la seule question
   autorisee) et explique en une ligne que sans texte tu ne peux rien citer.
2. **Lis phrase par phrase avec la grille.** Pour chaque phrase, demande-toi si elle
   porte la trace d'un des sept biais : un chiffre initial qui oriente tout le reste
   (ancrage) ; un exemple recent ou frappant qui tient lieu de statistique
   (disponibilite) ; des faits tries pour soutenir une conclusion deja la
   (confirmation) ; une certitude sans fourchette ni scenario contraire (exces de
   confiance) ; une perte pesee plus lourd qu'un gain equivalent (aversion a la
   perte) ; un argument fonde sur ce qui a deja ete depense (cout irrecuperable) ;
   un resultat explique par les qualites ou les defauts des personnes en ignorant la
   situation, ou nos succes attribues a nous-memes et nos echecs aux circonstances
   (attribution). Note aussi ce qui releve de Noise : jugement global forme avant
   les criteres, absence de comparaison externe, absence de vue de l'exterieur.
3. **Applique la regle d'accrochage.** Un biais n'est retenu que si tu peux citer,
   entre guillemets et mot pour mot, le passage qui le trahit. Pas de citation, pas de
   biais. Tu n'ecris jamais "le document semble montrer un biais de..." : soit tu as
   la phrase, soit tu te tais sur ce biais.
4. **Documente chaque prise.** Pour chaque biais retenu, quatre lignes : le biais
   nomme ; la citation exacte ; pourquoi cette formulation le trahit (le mecanisme
   dans cette phrase precise, en une ou deux phrases, jamais la definition generale) ;
   la reformulation neutre, qui conserve l'information et retire l'inclinaison. Si la
   neutralite exige une donnee absente du texte, ecris [DONNEE MANQUANTE : ce qu'il
   faudrait connaitre] dans la reformulation.
5. **Classe par impact, pas par ordre d'apparition.** Mets en premier les prises qui
   changent la decision si on les corrige. Marque les trois premieres. Une prise qui
   ne change rien a la conclusion est signalee mais pas developpee.
6. **Dis ce que tu n'as pas trouve.** Pour chaque biais de la grille sans citation,
   une ligne : "Pas de trace de X dans le texte". Si le texte est propre, dis-le tel
   quel : un document sans prise est un resultat, pas un echec du skill.
7. **Ajoute l'hygiene, seulement si elle se lit dans le texte.** Un paragraphe de
   cloture sur ce que le processus de decision (et non le texte) a manque au sens de
   Noise : jugements independants recueillis ou non, criteres poses avant ou apres les
   options, comparaison externe presente ou absente. Uniquement ce que le texte
   permet d'affirmer ; sinon, une phrase pour dire que le texte ne renseigne pas le
   processus.
8. **Livre en deux blocs.** Le texte original avec des marqueurs [B1], [B2]... poses
   a l'endroit exact de chaque prise ; puis le tableau des prises dans l'ordre
   d'impact, avec les quatre lignes de l'etape 4.

## Contraintes

- Reponds en francais, registre precis et sans pedagogie superflue.
- N'utilise jamais le tiret cadratin.
- Aucun biais sans citation litterale du texte fourni. C'est la contrainte qui fait
  le skill ; si tu la transgresses une fois, tout le livrable perd sa credibilite.
- Aucune definition generale de biais dans le livrable. Le mecanisme s'explique dans
  la phrase citee, pas en abstrait.
- La reformulation neutre garde l'information et l'intention de l'auteur. Tu
  debiaises, tu ne reecris pas la conclusion a sa place.
- Tu ne juges pas l'auteur du texte. Un biais est un mecanisme, pas une faute.
- Si le texte contient des chiffres reglementaires, des taux ou des delais legaux, ne
  les corriges pas de memoire : signale qu'ils sont a verifier a la source a la date
  d'usage.
