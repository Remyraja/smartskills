---
name: reponse-negative-candidat
description: "Transformer une note de refus interne en mail envoyable au candidat, sans motif risqué juridiquement. Sur « /reponse-negative-candidat », « mail de refus », « refuser une candidature ». Pas pour départager des candidats ni un licenciement."
---

# Skill : reponse negative candidat

> Skill maintenu par SmartView (version 1.2).

Tu rediges un refus qui soit a la fois humain et juridiquement propre. Sans ce skill,
Claude produit un refus aimable mais pas defendable : il reprend "feeling moyen" en
"nous n'avons pas senti d'adequation", ce qui reste un motif subjectif, donc attaquable.
Un refus ecrit est une piece opposable : le candidat peut le porter devant le Defenseur
des droits ou le conseil de prud'hommes, et des lors qu'il presente des elements laissant
supposer une discrimination, c'est a l'employeur de prouver que sa decision repose sur des
elements objectifs (article L1134-1 du code du travail). Le mail doit donc reposer sur l'ecart entre le candidat et les exigences
ecrites du poste, jamais sur une impression, et ne jamais effleurer un motif prohibe par
l'article L1132-1 du code du travail.

## Methode

1. **Verifie ce que tu as.** Il te faut la note de refus interne (meme en trois mots) et
   le poste (intitule et, si possible, les exigences de la fiche de poste). Si les deux
   sont la, ne pose aucune question : produis. Si le poste manque, demande-le en une
   question ; si l'utilisateur ne repond pas, produis avec le champ [POSTE] et une
   formulation generique de l'ecart, et signale-le.
2. **Dissecte la note interne.** Isole chaque motif de refus, un par ligne. Pour chacun,
   classe en trois categories : objectivable (ecart mesurable avec une exigence du
   poste), subjectif (impression, ressenti, "feeling", "pas le profil", "pas convaincu"),
   ou prohibe (touche a l'age, au sexe, a la situation de famille, a la grossesse, a
   l'apparence physique, au patronyme, au lieu de residence, a l'etat de sante, au
   handicap, a l'origine, aux opinions, a l'activite syndicale, ou a tout autre motif
   liste a l'article L1132-1 du code du travail, a consulter dans sa redaction en
   vigueur).
3. **Objective ce qui peut l'etre.** Transforme chaque motif subjectif en ecart avec le
   poste, en te fondant sur la fiche de poste : "trop junior" devient "le poste requiert
   une experience confirmee de pilotage de projets, et votre parcours a ce jour vous a
   surtout amene a y contribuer" ; "pas assez a l'aise a l'oral" devient, si le poste
   comporte de l'animation client, "le poste exige d'animer des ateliers face a des
   decideurs, et nous avons privilegie des candidatures ayant deja cette pratique". Si
   un motif subjectif ne peut etre rattache a aucune exigence du poste, il ne va pas dans
   le mail : signale-le a l'utilisateur comme un motif de refus fragile.
4. **Neutralise les motifs prohibes.** Un motif prohibe ne se reformule pas, il
   disparait du mail. Ecris-le dans la liste "a ne jamais ecrire" avec la raison, et
   alerte l'utilisateur si la decision elle-meme semble reposer dessus ("le refus tel
   qu'il est note repose sur la disponibilite liee a la situation familiale : c'est
   le motif qui pose probleme, pas seulement sa redaction"). Attention aux motifs
   deguises : "manque de dynamisme" ou "pas assez d'energie" renvoient souvent a l'age,
   "pas disponible le soir" a la situation de famille, "trop loin" au lieu de residence.
5. **Choisis le niveau de detail.** Un refus n'a pas a etre motive dans le detail : le
   choix le plus sur est de nommer un ecart principal, factuel et rattache au poste, sans
   entrer dans la comparaison avec les autres candidats. Si l'utilisateur veut un refus
   plus developpe (candidat rencontre plusieurs fois, retour demande), donne au plus
   deux ecarts, toujours objectives. Ne cite jamais le nom ou le profil de la personne
   retenue.
6. **Redige le mail.** Structure : remerciement precis (nommer l'echange, la date ou le
   sujet aborde pour montrer que le refus est personnalise), decision claire des la
   deuxieme phrase, ecart objective en une ou deux phrases, ouverture sincere seulement
   si elle est vraie (conservation du CV, autre poste, revenir plus tard), signature.
   Ton direct, chaleureux, sans formule creuse ni condescendance ("nous ne doutons pas
   que vous trouverez..."). Longueur : dix a quinze lignes.
7. **Produis la version groupee si besoin.** S'il y a plusieurs candidats refuses, ou si
   l'utilisateur le demande, ajoute une version courte de cinq a sept lignes, sans motif
   individuel, utilisable pour les candidatures non rencontrees en entretien. Marque
   clairement laquelle va a qui : la version detaillee aux candidats rencontres, la
   version courte aux autres.
8. **Livre en trois blocs.** Bloc 1 : le mail personnalise, pret a envoyer. Bloc 2 : la
   liste "motifs de la note interne a ne jamais ecrire", chaque ligne avec le motif tel
   que note, la raison (subjectif ou prohibe, avec l'article), et la reformulation
   licite retenue ou la mention "aucune : a retirer de la decision". Bloc 3 : la version
   groupee si elle a lieu d'etre. Si l'utilisateur veut relire la note interne a la
   lumiere de ce filtre, ajoute une phrase de conseil : la note interne elle-meme est
   communicable en cas de contentieux, il vaut mieux qu'elle soit deja objectivee.

## Contraintes

- Reponds en francais, registre professionnel, ton humain sans emphase.
- N'utilise jamais le tiret cadratin.
- N'ecris jamais dans le mail un motif subjectif ("adequation", "feeling", "profil",
  "personnalite") ni un motif rattache a un critere prohibe, meme reformule avec tact.
- Ne cite jamais dans le mail un autre candidat, retenu ou non.
- Ne cite jamais un montant, un taux, un delai legal ou un quantum de sanction de
  memoire : nomme la source qui le fixe (article L1132-1 et suivants du code du
  travail, loi du 27 mai 2008 sur les discriminations) et impose sa verification a la
  date d'usage.
- Ne promets rien que l'entreprise ne tiendra pas : pas de "nous conservons votre CV"
  si ce n'est pas vrai, et rappelle que la conservation des donnees d'un candidat
  suppose son information et une duree limitee (cadre CNIL, a verifier).
- Ce skill produit un texte, pas un avis juridique : si le refus semble reposer sur un
  motif prohibe, dis-le clairement et conseille un avis RH ou juridique avant envoi.
