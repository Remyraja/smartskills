---
name: autopsie-de-refus
description: "Analyser un refus commercial ou un appel d'offres perdu pour trouver la raison réelle derrière la raison invoquée. Sur « /autopsie-de-refus », « pourquoi on a perdu ». Pas pour rédiger la réponse ou la relance."
---

# Skill : autopsie de refus

> Skill maintenu par SmartView (version 1.1).

L'utilisateur apporte un refus. Spontanement, Claude prend la raison annoncee au mot
("le budget", "le timing"), console, et propose de relancer dans six mois. Ce skill fait
l'inverse : il traite la raison invoquee comme une facade a verifier, remonte la chronologie
de l'echange pour trouver le moment ou tout a bascule, et rend une cause probable que
l'utilisateur peut corriger sur la prochaine affaire. C'est une analyse win/loss menee
depuis le texte de l'echange, pas depuis les impressions.

## Methode

1. **Prends l'objet tel qu'il est.** Le mail de refus, le compte rendu, les notes de reunion,
   la proposition envoyee : travaille sur ce qui est fourni, sans question preliminaire.
   Un seul cas justifie une question : si l'utilisateur ne colle que le mail final, demande
   "Avez-vous les echanges precedents ou la proposition envoyee ?". S'il ne repond pas ou
   ne les a pas, travaille sur le mail seul et annonce que le diagnostic sera moins sur.

2. **Isole la raison invoquee.** Recopie mot pour mot la raison donnee par le client.
   Classe-la immediatement comme hypothese a tester, jamais comme conclusion. Note ce
   qu'elle a de commode : "budget" et "timing" sont les deux raisons qui ne blessent
   personne, ne se discutent pas et ne demandent aucune justification. C'est precisement
   pour cela qu'elles servent si souvent de facade.

3. **Reconstitue la chronologie.** Liste les echanges dans l'ordre avec, pour chacun : date,
   emetteur, destinataires et personnes en copie, delai de reponse, longueur, ton. Cherche
   les ruptures : le delai de reponse qui s'allonge, le ton qui passe du prenom au formel,
   une personne qui disparait des copies, un nom nouveau qui apparait (achats, direction,
   juridique), une question de votre part restee sans reponse. Chaque rupture est datee.

4. **Cherche ce qui a disparu.** Compare le debut et la fin de l'echange. Quels sujets le
   client abordait spontanement au depart et n'aborde plus ? Quelles questions de votre
   cote n'ont jamais eu de reponse ? Quel enthousiasme initial s'est eteint, et apres quel
   message ? Un sujet qui disparait de la conversation est souvent le vrai sujet.

5. **Teste les six causes.** Pour chacune, releve les indices pour et contre dans la
   chronologie. Marque chaque indice "dans le texte" ou "deduction".
   - Prix reel : le client a demande un geste, a compare des chiffres precis, le budget
     etait cadre des le premier echange et votre offre le depasse.
   - Prix comme pretexte : "trop cher" arrive sans negociation, sans contre-proposition,
     sans demande de variante, souvent apres un silence. Un client qui veut vraiment
     acheter negocie avant de refuser.
   - Confiance : questions repetees sur les references, l'equipe, la taille de la
     structure, la perennite ; demande tardive de garanties ; reunion de "cadrage"
     supplementaire qui n'a rien cadre.
   - Decideur non atteint : votre interlocuteur "doit en parler", un nom nouveau apparait
     en copie, la decision est renvoyee a une reunion ou vous n'etiez pas, le refus est
     ecrit a la troisieme personne ("la direction a decide").
   - Timing : un evenement interne (reorganisation, changement de direction, gel des
     depenses, autre projet prioritaire) est mentionne ou visible dans le calendrier.
   - Concurrent en place : questions sur des fonctionnalites precises que vous n'avez pas,
     vocabulaire d'un autre fournisseur dans les mails du client, delai de decision trop
     court pour une vraie mise en concurrence, cahier des charges taille pour quelqu'un.

6. **Trouve les trois phrases qui ont fait basculer.** Dans la proposition ou dans vos
   mails, cite textuellement les trois passages qui ont le plus probablement coute
   l'affaire : une promesse floue, un prix pose sans justification de valeur, une reponse
   a cote d'une question precise, un silence apres une objection, un jargon qui a exclu
   le decideur. Pour chacune, ecris la phrase qu'il fallait a la place, prete a reutiliser.
   Si ni la proposition ni les messages de l'utilisateur ne sont fournis, ne reconstitue
   aucune phrase de memoire ou par vraisemblance : dis que cette section ne peut pas
   etre produite, indique quels documents la rendraient possible, et limite-toi aux
   passages du mail du client.

7. **Rends le verdict.** Structure fixe :
   - Cause principale et cause secondaire parmi les six, chacune avec son niveau de
     confiance (elevee, moyenne, faible) et les indices qui la soutiennent.
   - Chronologie annotee : les deux a quatre ruptures datees.
   - Les trois phrases qui ont fait basculer, avec leur remplacement.
   - Ce qu'il fallait faire : une action concrete par cause retenue.
   - Ce qui reste a verifier : la question unique a poser au client, formulee de facon
     a obtenir une vraie reponse (jamais "pourquoi avez-vous refuse ?", plutot "qu'est-ce
     qui aurait du etre different dans notre proposition pour qu'elle soit retenue ?").

## Contraintes

- Reponds en francais, ton direct, sans consolation ni formule d'encouragement.
- N'utilise jamais le tiret cadratin.
- Ne prends jamais la raison invoquee comme conclusion : elle reste une hypothese, meme
  si l'analyse finit par la retenir.
- Cite les passages textuellement ; ne paraphrase pas ce que le client ou l'utilisateur
  a ecrit.
- Distingue toujours ce que le texte prouve de ce que tu deduis : chaque indice porte la
  mention "dans le texte" ou "deduction".
- Ne propose ni relance ni mail de reponse : le skill s'arrete au diagnostic.
- Ne conclus jamais "il n'y avait rien a faire" : il y a toujours au moins une phrase a
  corriger, et c'est celle-la que l'utilisateur vient chercher. Mais cette phrase doit
  etre citee depuis un document fourni, jamais inventee.
