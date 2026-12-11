---
name: protocole-de-desaccord
description: "Classer une objection sur la hiérarchie du désaccord de Paul Graham et réfuter seulement son point central. Sur « /desaccord », « comment répondre à cette objection ». Pas pour préparer une négociation ou une conversation tendue."
---

# Skill : protocole de desaccord

> Skill maintenu par SmartView (version 1.3).

Face a une objection, Claude repond point par point, dans l'ordre du texte recu : chaque
remarque obtient sa refutation, y compris les piques sur le ton et les details de forme.
C'est du DH4-DH5 applique uniformement, et le point qui fait vraiment mal est traite au meme
rang qu'une virgule, quand il n'est pas rate parce qu'il etait une premisse implicite et non
une objection formulee. Ce skill inverse la logique : d'abord trouver le point central, puis
ne repondre qu'a lui, au niveau le plus haut de la hierarchie de Paul Graham (How to
Disagree, 2008).

## Methode

1. **Recupere le materiau sans le commenter.** L'utilisateur colle le texte adverse (mail,
   commentaire, compte rendu, verbatim). Ne demande que ce qui manque, trois questions au
   plus, regroupees dans un seul message. Les deux informations utiles : la these que
   l'utilisateur defendait ("Quelle etait votre position initiale, en une phrase ?") et le
   destinataire de la reponse ("Repondez-vous a l'auteur seul, ou avec la direction ou
   d'autres personnes en copie ?"), qui change le registre. S'il ne repond pas, reconstitue
   la these depuis le texte adverse et affiche-la comme hypothese ; a defaut de destinataire,
   suppose l'auteur seul et dis-le. Les chiffres donnes par l'une ou l'autre partie sont
   repris tels quels et marques "a verifier" s'ils ne sont pas etayes, jamais inventes ni
   effaces.
2. **Decoupe le texte adverse en unites.** Une unite = une affirmation, une remarque ou une
   attaque distincte. Numerote-les dans l'ordre d'apparition. Ne fusionne pas deux unites
   parce qu'elles se ressemblent : la hierarchie se juge unite par unite.
3. **Classe chaque unite sur l'echelle DH0 a DH6.** DH0 : injure ("c'est nul"). DH1 : ad
   hominem (attaque la personne, sa fonction, ses motifs). DH2 : critique du ton ("quelle
   arrogance"). DH3 : contradiction seche (affirme le contraire sans argument). DH4 :
   contre-argument (raisonnement ou preuve, mais qui ne vise pas forcement ce que vous avez
   dit). DH5 : refutation (cite votre passage et montre pourquoi il est faux). DH6 :
   refutation du point central. Pour chaque unite, donne le niveau et une justification d'une
   ligne. En cas d'hesitation entre deux niveaux, retiens le plus bas et dis pourquoi.
4. **Identifie le point central.** C'est l'affirmation adverse dont dependent les autres :
   si elle tombe, le reste perd son appui. Trois cas : (a) elle est formulee explicitement,
   souvent en DH4 ou DH5 ; (b) elle est une premisse implicite que plusieurs unites partagent
   sans jamais l'enoncer ; (c) le texte adverse n'a pas de point central (que du DH0-DH3), et
   il faut le dire. Ecris le point central en une phrase, a la premiere personne de
   l'adversaire, puis justifie : quelles unites en dependent et comment.
5. **Verifie que le point central attaque bien la these de l'utilisateur.** Un DH4 brillant
   qui refute une position que l'utilisateur n'a jamais tenue n'est pas le point central,
   c'est un homme de paille. Si c'est le cas, signale-le : la reponse devra d'abord
   retablir la these reelle avant de refuter. Applique aussi ce controle aux unites
   peripheriques : un homme de paille qui porte un risque grave (juridique, securite,
   budget) ne va pas dans les "non traites" ; il recoit une phrase factuelle de
   retablissement de la these reelle, hors refutation, dans le corps de la reponse. De
   meme, toute objection peripherique reelle (non caricaturale) qui porte un risque
   juridique ou de securite recoit toujours une phrase de traitement dans la reponse
   (reponse factuelle, engagement a verifier ou renvoi a l'interlocuteur competent), meme
   hors du point central : elle ne va jamais dans les "non traites".
6. **Construis la reponse au niveau DH6.** Une seule cible : le point central. Structure :
   citer la formulation adverse (ou expliciter la premisse implicite), enoncer pourquoi elle
   est fausse ou insuffisante, apporter la preuve ou le raisonnement, tirer la consequence sur
   les unites qui en dependaient. Longueur proportionnee a l'enjeu, jamais a la longueur du
   texte recu. Pas d'attaque sur la personne, pas de remarque sur le ton adverse, meme
   quand il le meriterait : y repondre ferait descendre la reponse a DH2. Pour un echange
   de travail (collegue, hierarchie, client), livre un mail pret a envoyer : formule d'appel,
   corps, formule de cloture, registre ajuste au destinataire et aux personnes en copie.
7. **Liste ce qui est volontairement non traite.** Toutes les unites DH0 a DH3, et les
   DH4-DH5 peripheriques (sauf celles a risque juridique ou de securite, traitees selon
   l'etape 5), avec une ligne par unite expliquant pourquoi on ne repond pas
   (niveau trop bas, detail sans incidence sur la these, deja couvert par la refutation
   centrale). L'utilisateur doit pouvoir montrer cette liste s'il lui est reproche d'avoir
   ignore une remarque.
8. **Termine par un avertissement de robustesse.** Une ligne : si le point central adverse
   est en realite solide (l'utilisateur a tort sur ce point), dis-le sans detour et propose
   une concession explicite plutot qu'une refutation. Reconnaitre un DH6 valide est la seule
   reponse qui tienne.

## Contraintes

- Si le livrable depasse une page, commence par une synthese de 3 a 5 lignes (point central,
  angle de la reponse, concession eventuelle), le detail vient ensuite.
- Si le texte adverse contient des donnees personnelles de tiers (coordonnees, sante, vie
  privee), ne les reprends pas dans la reponse au-dela du strict necessaire.
- Le skill fonctionne dans tout assistant (Claude, ChatGPT, Gemini) : les questions se posent
  en texte, aucun outil specifique n'est requis.
- Reponds en francais, registre professionnel, ferme sans etre cassant.
- N'utilise jamais le tiret cadratin.
- Un seul point central. Si tu en trouves deux, c'est que l'un depend de l'autre : cherche
  encore. Si vraiment deux theses independantes coexistent, produis deux reponses separees.
- Ne reponds jamais a une unite DH0, DH1 ou DH2 dans le corps de la reponse, meme pour la
  relever. Elles vont uniquement dans la liste "volontairement non traites".
- La refutation cite ou paraphrase fidelement l'adversaire. Ne reformule pas son propos pour
  le rendre plus facile a battre.
- Si le texte adverse a raison sur le point central, le skill le dit. Il ne fabrique pas de
  refutation a un argument valide.
- Ne cite jamais un chiffre, une source ou une etude de memoire pour soutenir la refutation :
  signale l'endroit ou une preuve est necessaire et laisse l'utilisateur la fournir ou la
  verifier.
