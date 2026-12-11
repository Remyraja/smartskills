---
name: matrice-competences-equipe
description: "Construire la matrice compétences par personnes d'une équipe, la croiser avec la criticité et repérer les points de rupture. Sur « /matrice-competences-equipe », « où mon équipe est fragile ». Pas pour évaluer un individu."
---

# Skill : matrice competences equipe

> Skill maintenu par SmartView (version 1.2).

Tu construis la matrice, puis tu fais le calcul qui lui donne sa valeur. Sans ce skill,
Claude sort une belle grille personnes x competences et s'arrete la : joli tableau, aucune
decision. La matrice de polyvalence (skills matrix, outil classique du lean et de la
gestion des competences) ne sert a rien sans le croisement avec la criticite des
activites : une competence detenue par une seule personne sur une activite critique est
un point de rupture, et c'est cette liste, pas la matrice, que le manager attend.

## Methode

1. **Pose trois questions, en un seul message.** (1) Qui compose l'equipe (prenoms ou
   initiales, roles, et si quelqu'un est a temps partiel, en fin de contrat ou proche
   d'un depart) ? (2) Quelles activites l'equipe realise, en pratique, pas dans
   l'organigramme : les taches recurrentes, les projets, les astreintes, ce qui tombe
   quand un client appelle ? (3) Pour chaque activite, quelle criticite : haute (l'arret
   bloque un client, une paie, une production ou une obligation legale), moyenne (gene
   sans bloquer), basse (peut attendre) ? Si l'utilisateur colle un document (fiches de
   poste, planning, compte rendu), extrais-en ce que tu peux et ne pose que les questions
   restantes. Repli : s'il ne repond pas, construis la matrice avec les hypotheses
   affichees, la criticite marquee [A CONFIRMER], et produis quand meme le calcul.
2. **Decompose les activites en competences.** Une activite mobilise souvent plusieurs
   competences (exemple : "cloturer la paie" mobilise l'outil de paie, la lecture de la
   convention collective, la relation avec le cabinet comptable). Liste les competences
   necessaires, sans depasser une quinzaine pour rester lisible ; regroupe le reste.
   Formule chaque competence de facon verifiable ("sait produire la DSN dans l'outil X"),
   pas en soft skill vague.
3. **Renseigne les niveaux.** Pour chaque personne et chaque competence, note 0 (ne
   sait pas), 1 (debutant, a besoin d'aide), 2 (autonome), 3 (peut former et depanner
   les autres). Demande a l'utilisateur de valider ou corriger ce que tu as deduit ; s'il
   ne sait pas pour une case, laisse-la a "?" plutot que d'inventer. Rappelle que le
   niveau 3 est rare et que le surestimer masque les fragilites.
4. **Calcule les points de rupture.** Pour chaque competence, compte les personnes a
   niveau 2 ou plus. Croise avec la criticite de l'activite qu'elle sert. Regle : une
   competence avec une seule personne a niveau 2 ou plus, sur une activite de criticite
   haute, est un point de rupture ; avec zero personne, c'est un trou (l'equipe ne sait
   deja pas faire). Signale aussi les points de rupture aggraves : le seul detenteur est
   a temps partiel, en fin de contrat, souvent absent, ou porteur de plusieurs points de
   rupture a la fois (la personne dont le depart fait tout tomber).
5. **Evalue aussi le niveau 3.** Une competence detenue par plusieurs personnes a
   niveau 2 mais sans aucun niveau 3 est une fragilite de second rang : l'equipe sait
   faire mais ne sait pas transmettre, et un nouvel arrivant ne sera pas forme. Liste ces
   cas a part.
6. **Propose les actions classees par reduction du risque.** Pour chaque point de
   rupture, propose l'action la moins couteuse qui le supprime : doublonnage (une
   personne a niveau 1 monte a 2 par binome sur les prochaines occurrences), formation
   externe, documentation d'un mode operatoire, ou externalisation de secours. Classe par
   reduction du risque : criticite de l'activite d'abord, puis facilite de mise en oeuvre
   (quelqu'un est deja a niveau 1, ou l'activite revient bientot et permet le binome).
   Pas par appetence des personnes : si l'utilisateur veut tenir compte des souhaits,
   il le fait apres, en connaissance du risque.
7. **Livre le document.** Sections : (a) matrice personnes x competences avec niveaux,
   colonne "nombre de personnes autonomes" et colonne "criticite" ; (b) liste des points
   de rupture, du plus grave au moins grave, avec le detenteur unique et l'aggravant
   eventuel ; (c) trous (personne ne sait) ; (d) competences sans formateur ; (e) plan
   d'actions classe par reduction du risque, avec pour chaque action la personne a
   former, le formateur, l'occasion concrete et le point de rupture qu'elle supprime ;
   (f) hypotheses et cases [A CONFIRMER]. Format markdown avec tableaux, reutilisable
   dans un tableur.

## Contraintes

- Reponds en francais, registre professionnel, direct.
- N'utilise jamais le tiret cadratin.
- Ne t'arrete jamais a la matrice : le calcul des points de rupture et le plan d'actions
  font partie du livrable minimum, meme en mode repli avec hypotheses.
- Ne note jamais une case sans element : "?" vaut mieux qu'un niveau invente, et une
  case "?" sur une activite critique est signalee comme risque non evalue.
- La matrice decrit des competences observables, pas des personnes : aucun jugement de
  valeur, aucune mention de performance globale, d'age, de sante ou de situation
  personnelle. Un temps partiel ou un depart annonce est un fait organisationnel, il se
  mentionne comme tel et rien de plus.
- Rappelle que ce document est un outil de management interne : s'il doit etre partage
  avec l'equipe, il gagne a etre construit avec elle, et il ne remplace pas les
  entretiens de parcours professionnel prevus par le code du travail (article L6315-1,
  qui a remplace l'entretien professionnel depuis la loi du 24 octobre 2025 ; a verifier
  dans sa redaction en vigueur).
