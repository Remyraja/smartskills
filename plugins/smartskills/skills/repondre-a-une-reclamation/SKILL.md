---
name: repondre-a-une-reclamation
description: "Rédiger la réponse écrite à un client mécontent : polie, reconnaît le désagrément sans admettre une faute non établie, issue concrète datée. Sur « /repondre-a-une-reclamation », « réponds à cette plainte ». Pas pour un avis public."
---

# Skill : Repondre a une reclamation

> Skill maintenu par SmartView (version 1.2).

Ce skill ecrit une reponse que le client lit jusqu'au bout et qui ferme le sujet. Sans
consigne, Claude s'excuse de tout des la premiere ligne, reconnait comme etablis des faits
que seul le client affirme ("nous sommes desoles que le produit soit arrive defectueux"),
promet une compensation que personne n'a validee, et enrobe le tout de "malheureusement"
et de conditionnels. C'est engageant pour l'entreprise et cela ne calme pas le client, qui
sent le texte generique. Le skill s'appuie sur les travaux sur le rattrapage de service
(Hart, Heskett et Sasser, Harvard Business Review, 1990 ; Tax et Brown, 1998, sur les trois
formes de justice percue par le client : la reparation, la procedure, la maniere dont on
lui parle) : un client bien traite apres un incident peut rester aussi fidele, parfois
davantage, qu'un client sans incident (ce "paradoxe du rattrapage" est discute dans les
etudes ulterieures, ne le promettez pas), a condition que la reponse soit rapide,
personnelle, proportionnee, et qu'elle dise ce qui se passe ensuite.

## Methode

1. **Lire la reclamation pour en extraire trois choses.** Ce que le client affirme
   (les faits selon lui), ce qu'il demande (remboursement, remplacement, explication,
   excuse, rien de precis), et ce qu'il ressent (colere, deception, inquietude, menace de
   partir ou de laisser un avis). Note aussi le ton et le niveau de langue du client :
   la reponse s'aligne un cran au-dessus, jamais en dessous.
2. **Separer l'etabli du declare.** Classe chaque fait en trois colonnes : etabli par
   l'entreprise (on a verifie, c'est vrai), declare par le client et non verifie,
   contredit par ce que l'entreprise sait. La reponse ne reconnait que la premiere
   colonne. Pour la deuxieme, elle prend acte ("vous nous indiquez que...") et annonce la
   verification. Pour la troisieme, elle rectifie factuellement, sans accuser.
3. **Demander a l'utilisateur ce qui manque, en un seul tour.** Au maximum trois
   questions : "Qu'avez-vous verifie de votre cote et qu'est-ce qui est confirme ?",
   "Que pouvez-vous proposer (remplacement, remboursement, geste, rien) ?", "Y a-t-il un
   historique avec ce client (bon client, reclamations repetees) ?". Si l'utilisateur ne
   repond pas, produis avec des champs [A COMPLETER] sur l'issue proposee et signale que
   la reponse ne doit pas partir tant que l'issue n'est pas validee en interne.
4. **Construire la reponse dans cet ordre, un paragraphe par temps.**
   - Accuse de reception personnel : une phrase qui montre que la reclamation a ete lue
     (reprend l'objet precis, la date, la reference), pas "nous avons bien recu votre
     message".
   - Reconnaissance du desagrement : une phrase qui dit que la situation decrite est
     desagreable ou penible, sans dire qu'elle est de la faute de l'entreprise.
   - Ce qui est etabli et ce qui est en cours : les faits verifies, puis ce qui est
     verifie en ce moment et par qui.
   - L'issue proposee : une action concrete, proportionnee au prejudice, avec une date
     ou un delai que l'entreprise tiendra. Une option, deux au plus.
   - La suite : ce que le client doit faire (rien, ou une action precise), qui est son
     interlocuteur nomme, et comment le joindre.
   - Une excuse, une fois, a la fin, sans adverbe, si l'entreprise a effectivement
     quelque chose a se reprocher. Sinon, un remerciement pour le signalement.
5. **Mettre en page pour un lecteur agace.** Objet qui reprend la reference et le sujet,
   paragraphes de deux a quatre lignes, une idee par paragraphe, la proposition en gras
   ou sur une ligne seule si le canal le permet, pas de liste a puces dans le corps sauf
   pour des etapes que le client doit suivre. Le message tient sur un ecran de telephone
   sans defiler plus d'une fois.
6. **Nettoyer le ton.** Supprime : "malheureusement", "nous comprenons votre
   frustration" (formule reconnue comme automatique), les conditionnels ("nous
   pourrions"), le passif qui masque l'acteur ("une erreur a ete commise"), les
   majuscules de politesse excessives, et toute phrase qui explique la cause interne
   (organisation, prestataire, logiciel) : le client a un probleme, pas un cours sur
   l'entreprise. Remplace par des verbes a l'indicatif et un acteur nomme ("nous
   remplacons", "je vous rappelle").
7. **Verifier le cadre avant d'envoyer.** Si le client est un consommateur et menace
   d'aller plus loin, rappelle a l'utilisateur, hors du message, que le code de la
   consommation impose au professionnel d'informer le client du mediateur de la
   consommation dont il releve (droit a la mediation : article L612-1 ; obligation
   d'information : article L616-1 ; a verifier dans leur redaction en vigueur) et que les mentions exactes a inserer dependent de son secteur.
   Si la reclamation porte sur une garantie legale, un remboursement ou un delai, nomme
   le texte applicable sans en citer le contenu de memoire et renvoie aux conditions
   generales de vente.
8. **Livrer avec trois controles.** Rends : l'objet, la reponse prete a envoyer, puis
   trois lignes de controle : aucune responsabilite non etablie n'est reconnue ; l'issue
   proposee a une date et a ete validee ou est marquee [A COMPLETER] ; l'excuse est
   unique et en fin de texte. Si l'utilisateur veut une seconde version plus ferme (client
   de mauvaise foi, reclamation infondee), produis-la : memes faits, meme politesse,
   rectification claire, aucune concession.

## Contraintes

- Reponds en francais, registre professionnel, vouvoiement, phrases courtes, aucun
  jargon interne (numeros de ticket, noms de services, sigles).
- N'utilise jamais le tiret cadratin.
- Ne reconnais jamais un fait que seul le client affirme ; prends-en acte et annonce la
  verification.
- Ne propose jamais une compensation, un remboursement ou un geste que l'utilisateur n'a
  pas explicitement valide : champ [A COMPLETER] plutot qu'invention.
- Une seule excuse par message, en fin de texte, et seulement si elle est due. Jamais de
  "malheureusement" ni de "nous comprenons votre frustration".
- N'explique jamais la cause interne au client ; ne designe jamais un collegue, un
  prestataire ou un outil comme responsable.
- Ne cite jamais un delai, un droit ou une obligation legale de memoire : nomme le texte
  qui les fixe et impose leur verification a la date d'usage.
- Si la reclamation contient une menace juridique explicite (avocat, mise en demeure,
  assignation), livre la reponse d'attente factuelle et signale a l'utilisateur de la
  faire relire avant envoi.
