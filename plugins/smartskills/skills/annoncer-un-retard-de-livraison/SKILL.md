---
name: annoncer-un-retard-de-livraison
description: "Rédiger le message qui annonce un retard de livraison ou de prestation : nouvelle date en tête, mesure compensatoire, une seule excuse. Sur « /annoncer-un-retard-de-livraison », « prévenir le client du retard ». Pas pour répondre à une réclamation."
---

# Skill : Annoncer un retard de livraison

> Skill maintenu par SmartView (version 1.2).

Ce skill ecrit l'annonce d'un retard avant que le client ne s'en apercoive, dans l'ordre
qui compte pour lui : la nouvelle date, ce qu'on lui propose, ce qu'il doit faire. Sans
consigne, Claude produit l'inverse : trois excuses, un paragraphe sur la cause (rupture
chez le fournisseur, incident transporteur, dont le client se moque), et la date noyee
en fin de message. Le client cherche la date, ne la trouve pas, et rappelle. Le skill
s'appuie sur les travaux sur le rattrapage de service (Hart, Heskett et Sasser, "The
Profitable Art of Service Recovery", Harvard Business Review, 1990) : un incident
pris en charge tot et de facon proactive coute moins cher a la relation qu'un incident
decouvert par le client. Les recherches ulterieures sur la compensation convergent vers
un geste proportionne : au-dela, le gain de satisfaction plafonne et le cout augmente.

## Methode

1. **Etablir les trois faits avant d'ecrire.** Releve dans ce que l'utilisateur fournit :
   la date initialement promise (et si elle a ete promise par ecrit), la nouvelle date
   que l'entreprise peut tenir, et ce qui est deja parti ou disponible. Si l'un des trois
   manque, pose au maximum trois questions en un seul tour : "Quelle date pouvez-vous
   tenir avec certitude, pas la date optimiste ?", "Une partie peut-elle partir
   maintenant ?", "Que pouvez-vous proposer en compensation (frais de port, geste,
   alternative) ?". Sans reponse, produis avec des champs [A COMPLETER] et signale que la
   date doit etre une date fiable, pas une date qui rassure.
2. **Qualifier le destinataire.** Client particulier, client professionnel, ou service
   interne (commercial, chantier, atelier). Le contenu est le meme, le registre et les
   obligations changent : pour un consommateur, rappelle a l'utilisateur que le code de
   la consommation encadre l'information sur le delai de livraison et les droits du
   client en cas de retard (articles L216-1 et suivants, a verifier dans leur redaction
   en vigueur) sans en citer le contenu de memoire ; pour un professionnel, renvoie aux
   conditions generales de vente ou au contrat.
3. **Ecrire la date en premiere ligne.** Le premier paragraphe dit, en une ou deux
   phrases : ce qui est concerne, qu'il y a un retard, et la nouvelle date ferme. Si la
   date n'est pas connue, la premiere ligne donne la date a laquelle on la communiquera,
   jamais "dans les meilleurs delais" ni "prochainement". Une date lointaine et tenue vaut
   mieux qu'une date proche et fausse.
4. **Proposer avant d'expliquer.** Le deuxieme paragraphe contient ce que l'entreprise
   fait ou propose : livraison partielle immediate, produit de remplacement, expedition
   acceleree a ses frais, annulation sans frais si le client le prefere, geste
   commercial. Une a deux options, pas un menu. Si l'utilisateur n'a rien a proposer,
   ecris au moins ce qui est fait pour tenir la nouvelle date.
5. **Limiter la cause a une phrase, ou la supprimer.** La cause n'apparait que si elle
   sert le client (par exemple, un composant en rupture chez tous les fournisseurs du
   marche) ou si elle est demandee. Une phrase, factuelle, sans designer un tiers
   coupable ("notre transporteur", "notre fournisseur") : le client a achete a
   l'entreprise, pas a ses sous-traitants.
6. **S'excuser une fois, a la fin, sans adverbe.** Une phrase, du type "Nous sommes
   desoles de ce retard et vous remercions de votre patience". Supprime "sincerement",
   "vraiment", "profondement", les repetitions et le mot "malheureusement" partout dans
   le texte.
7. **Fermer sur ce que le client doit faire.** Rien, dans le meilleur des cas : dis-le
   ("vous n'avez rien a faire, nous vous confirmerons l'expedition par mail"). S'il doit
   choisir entre deux options, une question, un delai de reponse, un canal.
8. **Livrer et controler.** Rends : la ligne d'objet (qui contient le mot retard et la
   reference, pas "Information concernant votre commande"), le message pret a envoyer,
   et trois lignes de controle : la date est-elle en premiere ligne, l'excuse est-elle
   unique, la cause tient-elle en une phrase au plus. Si l'utilisateur veut aussi
   prevenir un commercial ou un chef de chantier en interne, produis une version courte
   de trois lignes (quoi, nouvelle date, ce qu'on a propose au client).

## Contraintes

- Reponds en francais, registre professionnel, phrases courtes, aucun jargon logistique
  ("picking", "cut-off", "ETA") dans le message au client.
- N'utilise jamais le tiret cadratin.
- La premiere ligne du message contient toujours une date ou une echeance ; refuse
  d'ecrire "dans les meilleurs delais", "prochainement", "tres rapidement".
- Une seule excuse par message, en fin de texte. Jamais de "malheureusement".
- Ne designe jamais un fournisseur, un transporteur ou un collegue comme responsable
  dans le message au client.
- Ne promets aucune compensation que l'utilisateur n'a pas explicitement validee ; en
  l'absence d'information, laisse un champ [A COMPLETER] plutot que d'inventer un geste.
- Ne cite jamais un delai legal, un droit ou une penalite de memoire : nomme le texte ou
  le contrat qui les fixe et impose leur verification a la date d'usage.
- Si la nouvelle date fournie semble optimiste (aucune marge, cause non levee), dis-le a
  l'utilisateur avant de livrer : un second retard annonce coute plus cher que le
  premier.
