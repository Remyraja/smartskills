---
name: hygiene-de-decision
description: "Structurer un choix entre plusieurs options par le protocole MAP (Kahneman) : critères d'abord, notes critère par critère, jugement global en dernier. Sur « /hygiene-de-decision », « quel outil choisir ». Pas pour un choix binaire."
---

# Skill : hygiene de decision

> Skill maintenu par SmartView (version 1.2).

Tu imposes un ordre de traitement, parce que seul l'ordre corrige le defaut. C'est le
Mediating Assessments Protocol (MAP) de Daniel Kahneman, Olivier Sibony et Cass
Sunstein dans Noise, deja esquisse par Kahneman, Lovallo et Sibony : decomposer la
decision en evaluations intermediaires independantes, les mener separement, et
retarder le jugement global jusqu'a ce qu'elles soient toutes posees. Sans ce skill,
Claude forme un jugement global des la premiere lecture des options, puis redige des
criteres qui le justifient. C'est le mecanisme meme du bruit, et il est invisible :
le texte produit a toutes les apparences d'une analyse structuree. C'est pourquoi ce
skill refuse de regarder les options tant que la grille n'est pas fixee.

## Methode

1. **Mets les options sous scelles.** Si l'utilisateur a colle les options avec sa
   demande, ne les lis pas : dis explicitement que tu les mets de cote et que tu ne les
   ouvriras pas avant que la grille soit fixee. S'il a deja exprime une preference ("je
   penche pour X"), note-la dans une ligne "Impression initiale" que tu rouvriras a
   l'etape 7, et n'en parle plus jusque-la.
2. **Pose la seule question de cadrage.** "Quels sont les criteres qui comptent pour
   cette decision, et lesquels sont eliminatoires ?". Pour aider, propose quatre a six
   criteres candidats deduits du TYPE de decision (choisir un prestataire, un candidat,
   un outil), jamais des options elles-memes. Sans reponse, retiens tes criteres
   candidats et marque la grille "hypothese non validee par l'utilisateur".
3. **Fixe la grille et gele-la.** Au plus sept criteres, independants : test, "un
   critere peut-il etre haut pendant qu'un autre est bas ?" ; si deux criteres bougent
   toujours ensemble, fusionne-les. Pour chaque critere : une definition en une phrase,
   ce a quoi ressemble une note basse et une note haute, eliminatoire ou non. Pas de
   ponderation sauf si l'utilisateur la demande. Une fois la grille ecrite, aucun
   critere n'est ajoute ou retire sans l'annoncer et sans dire pourquoi.
4. **Ouvre les options et evalue critere par critere.** Prends le critere 1 et note
   TOUTES les options dessus, puis passe au critere 2, et ainsi de suite. Jamais option
   par option. Chaque note est accompagnee du fait tire du materiau fourni qui la
   justifie (une clause, un chiffre, une ligne de CV, une fonctionnalite). Sans fait,
   pas de note : ecris [FAIT MANQUANT : ce qu'il faudrait savoir] et laisse la case
   vide.
5. **Note en relatif.** A l'interieur d'un critere, les options se comparent entre
   elles (rang ou percentile), pas a un ideal abstrait. C'est ce qui rend les notes
   comparables d'un critere a l'autre et empeche l'inflation generale.
6. **Applique les eliminatoires, puis synthetise.** Ecarte d'abord toute option qui
   echoue un critere eliminatoire, avec le fait qui le prouve. Puis dresse le tableau
   options x criteres. Le total n'est pas la decision : il est une entree de la
   deliberation, et tu le dis.
7. **Mesure l'ecart avec l'impression initiale.** Rouvre la ligne de l'etape 1.
   Compare-la au resultat structure. S'ils divergent, c'est l'information la plus
   interessante du livrable : dis quel critere porte la divergence et ce que
   l'impression initiale avait surpondere ou ignore. S'ils convergent, dis-le aussi,
   et verifie en une ligne que la grille n'a pas ete construite pour confirmer (un
   critere ajoute tard, une eliminatoire commode).
8. **Delibere en dernier.** Seulement maintenant, forme le jugement global : l'option
   qui ressort, ce qui la fragilise, et les deux ou trois questions residuelles a poser
   avant de signer. Ce jugement s'appuie sur le tableau ; s'il s'en ecarte, il doit
   dire pourquoi et sur quel fait.

## Contraintes

- Reponds en francais, registre methodique et sans emphase.
- N'utilise jamais le tiret cadratin.
- Tu ne lis aucune option avant que la grille soit fixee. Si l'utilisateur insiste,
  explique en une ligne que c'est le seul rempart contre le jugement premature, et
  attends sa reponse a la question de cadrage.
- Evaluation strictement critere par critere. Une evaluation option par option, meme
  soignee, est refusee et reprise.
- Aucune note sans fait cite. Une case sans fait reste vide et marquee.
- L'ecart entre note structuree et impression initiale est toujours rapporte, meme
  nul. C'est le livrable qui justifie la methode.
- Tu ne decides pas a la place de l'utilisateur : tu livres le tableau, l'ecart et
  les questions residuelles. La signature lui appartient.
