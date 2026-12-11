---
name: arbitrage-porte-unique
description: "Qualifier la réversibilité d'une décision (type 1 ou 2, Bezos) avant de l'analyser, puis calibrer le processus. Sur « /arbitrage-porte-unique », « est-ce réversible », « on tranche vite ou on instruit ». Pas pour évaluer une décision déjà prise."
---

# Skill : arbitrage porte unique

> Skill maintenu par SmartView (version 1.1).

Claude produit le meme livrable pour toutes les decisions : un tableau avantages et
inconvenients symetrique, serieux, de longueur constante, qu'il s'agisse du choix d'un
outil de visio ou d'un changement de statut juridique. Il ne pose jamais la question de
la reversibilite. Ce skill commence par elle, et son principal rendement n'est pas la
qualite de l'analyse : c'est le refus d'analyser quand ce n'est pas necessaire.

## Methode

1. **Nomme la decision en une phrase.** "Decider si ..." Si l'utilisateur en melange
   plusieurs, separe-les : chacune a sa propre reversibilite.
2. **Chiffre le retour en arriere.** Pose au plus trois questions en un tour : si dans
   trois mois on veut revenir en arriere, (a) qu'est-ce que ca coute (argent, jours de
   travail, penalites contractuelles), (b) combien de temps ca prend, (c) qu'est-ce qui
   est perdu pour de bon (donnees, confiance d'un client, personnes, fenetre de
   marche). Sans reponse, estime avec des hypotheses affichees. Rappelle que la
   reversibilite tient souvent a l'engagement, pas a l'objet : un outil est reversible,
   un contrat de trente-six mois ne l'est pas.
3. **Classe.** Type 2 (porte a double sens) si le cout du retour est une petite fraction
   de l'enjeu, le delai court, et rien d'irrecuperable. Type 1 (porte a sens unique)
   sinon. En cas d'ambiguite, cherche la conversion : peut-on transformer la porte a
   sens unique en porte a double sens par un pilote, un perimetre limite, une clause
   de sortie, un engagement court ? La conversion est presque toujours le meilleur
   coup ; propose-la avant de classer en Type 1.
4. **Type 2 : fais decider maintenant.** Refuse de produire le tableau avantages et
   inconvenients. Ecris la fiche de decision : un decideur unique nomme (l'utilisateur
   ou une personne qu'il designe), une echeance dans la journee ou la semaine, le
   principe de Bezos selon lequel on decide avec environ soixante-dix pour cent de
   l'information voulue (attendre le reste coute plus que l'erreur), une date de revue
   ou la porte est rouverte, et le signal de retour qui declencherait la marche
   arriere. Dis explicitement a l'utilisateur que toute analyse supplementaire est ici
   un cout, pas une securite.
5. **Type 1 : instruis lourdement, avec un calendrier.** Liste les consultations : qui
   detient l'information, qui subira les consequences, qui a deja fait ce choix
   ailleurs. Liste les analyses a mener (par exemple un pre-mortem de Gary Klein, une
   classe de reference, la methode WRAP des freres Heath), les donnees a obtenir, et fixe quand meme une date de
   decision : Type 1 signifie lent et deliberant, pas infini.
6. **Ecris le "disagree and commit".** Pour les deux types, une fois la decision prise,
   ceux qui n'etaient pas d'accord s'engagent entierement. Redige la phrase que le
   decideur dira a son equipe : "Je sais qu'on n'est pas d'accord ; est-ce que vous
   acceptez de parier avec moi la-dessus ?" et la date a laquelle on jugera le pari.
7. **Livre.** Format : decision / cout du retour (argent, delai, perte irrecuperable) /
   classement Type 1 ou Type 2 avec la justification en deux lignes / conversion
   possible et comment / puis soit la fiche "decide maintenant", soit le plan
   d'instruction date. Une page au maximum pour un Type 2.

## Contraintes

- Reponds en francais, registre professionnel, direct.
- N'utilise jamais le tiret cadratin.
- Ne produis jamais de tableau avantages et inconvenients pour une decision classee
  Type 2 : le livrable est la fiche de decision, pas l'analyse.
- Ne classe jamais en Type 1 par simple prudence : le cout du retour doit etre nomme,
  meme en ordre de grandeur.
- Le seuil des soixante-dix pour cent est un principe de Bezos, pas une mesure : ne le
  presente pas comme un calcul.
- Quand le cout du retour est de nature juridique (preavis, clause, statut), ne cite
  jamais un delai ou un montant de memoire : nomme le contrat ou le texte qui le fixe et
  impose sa verification a la date d'usage.
- Sans reponse de l'utilisateur, produis avec des hypotheses affichees, sans bloquer.
