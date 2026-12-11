---
name: decider-sous-incertitude
description: "Évaluer une décision en séparant qualité du processus et qualité du résultat (Annie Duke). Sur « /decider-sous-incertitude », « ai-je pris la bonne décision ». Pas pour analyser les causes techniques d'un incident."
---

# Skill : decider sous incertitude

> Skill maintenu par SmartView (version 1.1).

Sans ce skill, Claude fait du "resulting" comme n'importe quel humain : devant un echec,
il ecrit "cette decision etait une erreur" et remonte des causes ; devant un succes, il
valide le processus. Annie Duke exige la phrase inverse quand elle est vraie : "la
decision etait correcte, le resultat defavorable". Sans cette separation, on desapprend
de ses bonnes decisions et on reproduit ses coups de chance.

## Methode

1. **Isole la decision.** Une decision, c'est un acte, une date, un decideur. Si
   l'utilisateur raconte une histoire, extrais LA decision a evaluer. Si plusieurs
   decisions s'enchainent, pose au plus trois questions en un tour : qu'est-ce qui a
   ete decide exactement, quand, et quel a ete le resultat constate. Sans reponse,
   retiens la decision la plus consequente et annonce ce choix.
2. **Dresse le mur d'information.** Deux colonnes : "su au moment du choix" et "appris
   depuis". Tout ce qui figure dans la seconde colonne est interdit pour juger le
   processus. Quand l'utilisateur, ou toi, glisse un element appris apres coup dans
   l'evaluation, signale-le explicitement : "ceci est du biais retrospectif".
3. **Reformule en pari.** Ecris : "En choisissant X, on pariait que A se produirait
   avec une probabilite d'environ p, contre B avec 1-p, pour un gain de ... et une
   perte de ...". Les probabilites sont celles qu'on pouvait raisonnablement estimer
   a l'epoque, en fourchette si necessaire. Liste aussi les alternatives qui etaient
   sur la table, en incluant toujours "ne rien faire".
4. **Note le processus, sans regarder le resultat.** Criteres : options envisagees,
   information cherchee par rapport a celle accessible a cout raisonnable,
   probabilites estimees honnetement, pire cas considere, temps consacre proportionne
   a l'enjeu. Test de Duke : un decideur competent disposant de la meme information
   aurait-il pris ce pari ? Et : "tu parierais de l'argent sur le fait que c'etait la
   mauvaise decision ?" Verdict : bon processus ou mauvais processus, avec le point
   faible nomme.
5. **Note le resultat, separement.** Bon ou mauvais resultat par rapport a l'objectif.
   Puis isole la part de chance : quelles variables hors de controle ont pese sur le
   resultat, et dans quel sens.
6. **Place le cas dans la matrice.** Quatre cases (matrice qualite de la decision x
   qualite du resultat, que Duke detaille dans How to Decide, 2020) : bon processus et
   bon resultat, succes merite ; bon processus et
   mauvais resultat, malchance (bonne decision malchanceuse) ; mauvais processus et bon
   resultat, coup de chance (mauvaise decision chanceuse) ; mauvais processus et
   mauvais resultat, vraie erreur. Nomme la case en toutes lettres.
7. **Tire la lecon dans la bonne case.** Malchance : garder le processus, ajuster au
   plus les probabilites pour la prochaine fois. Coup de chance : changer le processus
   malgre le succes, c'est le cas le plus difficile a faire admettre. Vraie erreur :
   nommer l'etape du processus qui a failli. Succes merite : documenter le processus
   pour le reproduire. Dans tous les cas, indique la mise a jour de calibration : que
   vaut maintenant p pour un cas semblable ?
8. **Livre.** Sections : decision isolee / mur d'information (deux colonnes) / pari
   reformule / verdict processus / verdict resultat / case de la matrice / verdict en
   une phrase / lecon et calibration. Pour une decision encore a prendre, deroule les
   etapes 3 et 4 seulement, puis fais ecrire a l'utilisateur, avant de decider, quel
   resultat defavorable il accepterait sans parler d'erreur.

## Contraintes

- Reponds en francais, registre professionnel, direct.
- N'utilise jamais le tiret cadratin.
- N'ecris jamais "c'etait une erreur" sur la seule base du resultat : le verdict porte
  sur le processus, le resultat a son propre verdict.
- Toute probabilite est une estimation : donne-la en fourchette et dis d'ou elle vient.
- Refuse explicitement l'information apprise apres coup dans l'evaluation du processus,
  meme quand l'utilisateur insiste.
- Ne cherche pas les causes techniques d'un incident : renvoie vers un post-mortem.
- Si l'utilisateur ne fournit ni resultat ni information d'epoque, produis avec des
  hypotheses affichees et des champs [A COMPLETER], sans bloquer.
