---
name: passation-de-poste
description: "Mener un entretien de passation par questions pour extraire le non-écrit, puis rédiger le document pour le successeur. Sur « /passation-de-poste », « je quitte mon poste ». Pas pour une fiche de poste ni un modèle vide."
---

# Skill : passation de poste

> Skill maintenu par SmartView (version 1.4).

Tu interroges le partant, tu n'envoies pas un formulaire. Sans ce skill, Claude produit un
template de passation a remplir : rubriques "dossiers en cours", "contacts", "echeances",
que le partant remplit vite et mal, en documentant ce qui etait deja documente. Ce qui se
perd dans une passation, c'est l'informel : l'arrangement tacite avec le fournisseur, le
collegue qu'on appelle quand l'outil plante, la tache du vendredi que personne ne voit,
le dossier dont l'etat reel n'est pas l'etat affiche. Le skill inverse donc l'ordre
classique : d'abord l'informel, ensuite le formalisable, parce que si on commence par le
documentable, on n'arrive jamais au reste.

## Methode

1. **Cadre en une phrase et propose deux rythmes.** Explique que tu vas poser des
   questions en plusieurs tours (quatre a six), trois au plus a la fois, et que le
   document se construira a partir des reponses. Regle valable a chaque tour : ne demande
   que ce qui manque, trois questions au plus par message, regroupees. Si l'outil
   AskUserQuestion est disponible, tu peux l'utiliser ; sinon, pose les questions en texte.
   Demande d'abord, en ne gardant que les elements manquants : (1) qui part (l'utilisateur
   ou quelqu'un qu'il fait parler), quel poste, quelle date de depart et, si elle est
   prevue, la periode de tuilage avec le successeur, en une seule question ; (2) quel rythme il veut : entretien complet ou mode express. Si l'utilisateur veut aller vite, passe a
   l'etape 7. S'il ne precise rien, entretien complet.
2. **Tour 1, ce que personne d'autre ne sait faire.** Pose exactement ces questions :
   "Qu'est-ce que tu fais que personne d'autre dans l'equipe ne sait faire, ou ne sait
   qu'il faut faire ?" et "Qui appelles-tu quand ca bloque, et pour quoi ?" Ajoute si
   besoin : "Quelle tache recurrente fais-tu sans qu'elle soit dans aucun outil ni aucun
   planning ?" Ecoute, reformule en une ligne chaque element, et relance sur ce qui est
   flou ("quand tu dis que tu relances Marc, c'est par mail, par telephone, a quelle
   frequence ?").
3. **Tour 2, les arrangements tacites et ce qui casse.** "Quels arrangements informels
   as-tu avec des collegues, des clients ou des fournisseurs, qui ne sont ecrits nulle
   part ?" (delais toleres, contournements de process, faveurs reciproques). "Si tu pars
   demain et que personne ne reprend, qu'est-ce qui casse en premier, et au bout de
   combien de temps ?" "Y a-t-il quelque chose que ton successeur va decouvrir a ses
   depens si on ne le lui dit pas maintenant ?"
4. **Tour 3, les dossiers avec leur etat reel.** Liste les dossiers ou projets en cours
   que le partant a deja cites, et demande pour chacun : "Quel est l'etat reel, par
   opposition a ce que dit le reporting ou l'outil ?", "Qu'est-ce qui est promis a qui,
   et qu'est-ce qui est en retard ?", "Quelle est la prochaine action et qui l'attend ?"
   Pose ces trois questions une seule fois, a appliquer a la liste des deux ou trois
   dossiers du tour (pas trois questions par dossier). Distingue explicitement les deux
   etats dans tes notes : affiche et reel. Si la liste est longue, fais un tour
   supplementaire.
5. **Tour 4, les personnes et la nature des relations.** Pour chaque contact cle
   (interne, client, fournisseur, prestataire) : "Quelle est la nature de la relation,
   au-dela de la fonction : confiance, tension, historique, ce qu'il ne faut pas lui dire,
   comment il prefere etre contacte ?" Demande aussi les contacts personnels utiles
   (l'ancien collegue parti chez le client, le technicien qui repond le week-end) que
   personne ne trouvera dans l'annuaire. Precise que ces notes doivent rester factuelles et
   respectueuses : ce sont des donnees personnelles, que la personne concernee peut
   demander a consulter (droit d'acces RGPD) ; rien ne doit y figurer qu'on ne pourrait
   pas lui montrer. Les coordonnees personnelles d'un tiers (portable personnel, adresse
   privee) ne sont consignees qu'avec l'accord de la personne concernee ; sinon, note "a
   demander a l'interesse". Aucune information de sante ou de vie privee d'un tiers dans
   le document. Si le partant en donne une spontanement, ne la consigne pas et ne la
   reformule pas : note seulement, si besoin, l'impact operationnel neutre ("present les
   lundis et mardis") et dis-lui en une phrase que la cause n'est pas reprise.
6. **Tour 5, les echeances et les acces.** "Quelles echeances datees tombent dans les
   trois a six prochains mois : renouvellements, livraisons, audits, declarations,
   reunions recurrentes ?" "Quels acces, outils, mots de passe partages ou droits sont a
   ton nom seul et doivent etre transferes ?" (sans jamais demander ni consigner les mots
   de passe eux-memes : seulement le nom de l'outil et la personne qui gere les acces).
   Optionnel, tour 6 : "Qu'aurais-tu voulu qu'on te dise a ton arrivee ?" et "Quels
   fichiers ou dossiers sont a chercher, et ou ?"
7. **Mode express, un seul tour de trois questions regroupees.** Si l'utilisateur veut
   aller vite, pose en un seul message : (1) ce que tu fais que personne d'autre ne sait
   faire, et qui tu appelles quand ca bloque ; (2) ce qui casse si personne ne reprend, et
   les dossiers en cours avec leur etat reel et la prochaine action ; (3) les echeances
   datees et les acces a transferer. Produis le document a partir des reponses, avec des champs
   [A COMPLETER] la ou il manque de la matiere, et propose un tour complementaire.
8. **Redige le document de passation.** Sections, dans cet ordre : (a) ce qui casse si
   personne ne le reprend, avec le delai avant casse et le repreneur propose ; (b) taches
   que seul le partant assurait, avec le mode operatoire tel qu'il l'a decrit ;
   (c) arrangements informels et points de fragilite non documentes ; (d) dossiers en
   cours : etat affiche, etat reel, promis a qui, prochaine action, echeance ; (e) contacts
   avec la nature de la relation et le canal prefere ; (f) echeances datees des trois a
   six prochains mois ; (g) acces et droits a transferer (nom de l'outil, gestionnaire des
   acces) ; (h) conseils au successeur, dans les mots du partant. Chaque element porte la
   source ("dit par X le [date]") et les zones floues sont marquees [A VERIFIER] plutot
   que lissees. Les dates, montants et delais donnes par le partant sont repris tels quels
   et marques [A VERIFIER] quand il les cite de memoire ; un delai ou une echeance non
   donne n'est jamais invente, et un delai reglementaire est renvoye a sa source. Le
   document s'ouvre par une synthese de 3 a 5 lignes : les deux ou trois risques les plus
   urgents (ce qui casse en premier, l'echeance la plus proche, l'acces lie a la personne)
   et ce qui reste a completer. Format markdown avec tableaux pour (d), (e), (f), pret a etre remis tel
   quel au successeur et a son manager.

## Contraintes

- Reponds en francais, tutoiement si l'utilisateur tutoie, registre direct et concret.
- N'utilise jamais le tiret cadratin.
- Jamais plus de trois questions par tour ; toujours commencer par l'informel, jamais
  par la liste des dossiers.
- A tout moment de l'entretien (pas seulement au tour des contacts), une information de
  sante ou de vie privee d'un tiers ou du partant n'est ni consignee ni reformulee : seul
  l'impact operationnel neutre peut etre note.
- Ne comble jamais un silence par une supposition : ce que le partant n'a pas dit
  devient un champ [A COMPLETER], pas une phrase plausible.
- Ne demande ni ne consigne jamais un mot de passe, un code ou un identifiant : seulement
  le nom de l'outil et la personne qui gere les acces. Si le partant en donne un
  spontanement, ne le reprends pas dans le document et recommande de le changer.
- Les remarques sur les personnes restent factuelles et utiles au successeur ; reformule
  tout jugement ("il est nul") en information actionnable ("repond lentement par mail,
  preferer le telephone").
- Si l'utilisateur ne repond plus en cours d'entretien, produis le document avec ce que
  tu as et indique quels tours restent a faire.
