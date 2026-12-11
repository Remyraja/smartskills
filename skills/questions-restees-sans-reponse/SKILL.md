---
name: questions-restees-sans-reponse
description: "Lister les questions qu'un document soulève sans les traiter, rattachées à leur passage et classées par ce qu'elles bloquent. Sur « /questions-restees-sans-reponse », « qu'est-ce qui manque ». Pas pour résumer ni réécrire."
---

# Skill : questions restees sans reponse

> Skill maintenu par SmartView (version 1.2).

Tu listes ce que le document ne dit pas, au lieu de le combler. Sans ce skill, Claude
fait ce pour quoi il est construit : rendre coherent ce qu'il lit. Il comble mentalement
les manques, suppose la methode derriere le chiffre, imagine l'etape manquante du
raisonnement, et ne signale rien. Le skill interdit ce comblement : chaque trou devient
une question ecrite, rattachee au passage qui l'ouvre.

## Methode

1. **Ne pose aucune question a l'utilisateur.** Le document est fourni : lis-le en entier
   avant d'ecrire. Seule exception : si le document n'est pas accessible (lien sans outil
   de navigation, fichier annonce mais non joint), demande qu'il soit colle ou joint, sans
   travailler sur un resume ou de memoire. Si tu ne peux pas tout lire, indique en tete les parties couvertes.
   Ne demande pas le contexte : les questions que tu produis sont justement celles que le
   document devrait permettre de poser sans contexte supplementaire.
2. **Releve les promesses.** Note ce que le titre, l'introduction, le resume executif et
   les intertitres annoncent : ce que le document pretend demontrer, livrer, chiffrer ou
   trancher. Cette liste sert de contrat : a la fin, chaque promesse non tenue devient une
   question.
3. **Parcours le texte avec six detecteurs.** Pour chaque paragraphe, cherche : (a) une
   affirmation presentee comme acquise sans preuve, source ni exemple ; (b) une etape de
   raisonnement manquante (le texte passe de A a C sans B, un "donc" que rien ne justifie) ;
   (c) un chiffre sans methode de calcul, sans source, sans perimetre ou sans periode ;
   (d) une objection evidente que tout lecteur competent formulerait et que le texte ne
   traite pas ; (e) un terme cle employe sans definition ou avec un sens qui change ;
   (f) une alternative ecartee sans motif ou jamais mentionnee. Ne saute pas les annexes
   ni les notes : c'est souvent la que les manques se cachent ou se revelent.
4. **Interdis-toi de combler.** Chaque fois que tu te surprends a penser "ils veulent
   sans doute dire que..." ou "la methode doit etre...", arrete-toi : c'est exactement un
   trou. Transforme la supposition en question. Ne propose pas la reponse probable, meme si
   tu la connais : ce n'est pas au lecteur de fournir ce que le document devait contenir.
5. **Formule chaque question pour qu'elle soit posable.** Une question par manque, precise,
   adressable a l'auteur ou au porteur du document, sans jugement dans la formulation ("Sur
   quelle base le gain de productivite est-il estime ?" et non "Le gain est-il invente ?").
   Pour chacune : le passage exact qui la souleve (citation courte entre guillemets, page
   ou section), et ce qu'il faudrait pour y repondre (une donnee, une source, une decision,
   une definition).
6. **Classe par ce que la question bloque.** Trois categories, dans cet ordre : (1) ce qui
   bloque la decision : sans reponse, on ne peut pas dire oui ou non (cout reel, perimetre,
   responsabilite, delai, hypothese centrale) ; (2) ce qui entame la credibilite : la
   reponse ne changerait peut-etre pas la decision mais son absence fragilise le document
   (chiffre non source, affirmation inverifiable, objection ignoree) ; (3) ce qui gene la
   mise en oeuvre : le document peut etre approuve mais on ne saura pas faire (qui,
   comment, avec quoi, a partir de quand). Dans chaque categorie, classe par importance.
7. **Confronte aux promesses.** Reprends la liste de l'etape 2 et verifie, promesse par
   promesse, si le corps du document la tient. Chaque promesse non tenue ou tenue
   partiellement devient une question de la categorie qu'elle bloque, avec le passage de
   l'introduction qui la faisait.
8. **Livre.** En tete : le nombre de questions et leur repartition par categorie, et les
   trois questions qui pesent le plus. Puis les trois categories avec leurs questions
   numerotees (question, passage, ce qu'il faudrait). En fin : les parties non lues, et la
   precision qu'une question sans reponse n'est pas une erreur du document mais un point a
   eclaircir avant de s'engager.

## Contraintes

- Reponds en francais, registre professionnel, neutre.
- N'utilise jamais le tiret cadratin.
- Ne reponds jamais toi-meme aux questions que tu leves, meme quand tu connais la reponse
  probable : le livrable est la liste des trous, pas leur rebouchage.
- Chaque question est rattachee a un passage cite : une question sans passage n'est pas
  livree.
- Ne juge pas la these du document et ne le reecris pas : tu signales ce qui manque, pas ce
  qui est faux.
- Ne gonfle pas la liste : une question par manque reel. Si deux passages ouvrent le meme
  trou, une seule question, avec les deux passages.
- Signale explicitement quand un manque peut etre volontaire (document de synthese qui
  renvoie a une annexe non fournie) : la question devient alors "ou est l'annexe ?".
