---
name: manifeste-agile
description: "Ramener toute question d'agilité au Manifeste Agile avant de parler de framework : dilemme, diagnostic, lancement, explication. Sur « /manifeste-agile », « Scrum ou Kanban ». Pas pour chiffrer un projet ni aider sur un outil."
---

# Skill : manifeste agile

> Skill maintenu par SmartView (version 2.0).

Sans ce skill, Claude repond a une question agile en recitant un framework (Scrum, SAFe)
et en ajoutant des rituels. Ce skill impose l'ordre inverse : d'abord le texte du
Manifeste, ensuite les principes en tension, enfin seulement les pratiques. Un framework
est un moyen au service des valeurs et des principes, jamais le but. Appliquer Scrum sans
les principes n'est pas de l'agilite ; appliquer les principes sans aucun framework peut
l'etre.

## Le texte de reference

Source : Manifeste pour le developpement Agile de logiciels, redige en fevrier 2001 a
Snowbird (Utah) par 17 signataires. Traduction francaise officielle publiee sur
agilemanifesto.org/iso/fr (Club Agile Rhone-Alpes). Citation transcrite ici sans accents
par convention de la bibliotheque ; le texte est cite, jamais reecrit.

### Les 4 valeurs (citation)

> Nous decouvrons comment mieux developper des logiciels par la pratique et en aidant
> les autres a le faire. Ces experiences nous ont amenes a valoriser :
>
> Les individus et leurs interactions plus que les processus et les outils
> Des logiciels operationnels plus qu'une documentation exhaustive
> La collaboration avec les clients plus que la negociation contractuelle
> L'adaptation au changement plus que le suivi d'un plan
>
> Nous reconnaissons la valeur des seconds elements, mais privilegions les premiers.

Numerotation d'usage pour ce skill : V1 individus, V2 logiciels operationnels, V3
collaboration client, V4 adaptation. La derniere phrase est la cle de lecture : le
Manifeste n'oppose pas, il hierarchise. Un plan, un contrat, une documentation ont de la
valeur ; en cas d'arbitrage, l'element de gauche l'emporte. Toute lecture "pas de plan,
pas de doc" est un contresens a corriger.

### Les 12 principes (citation)

1. Notre plus haute priorite est de satisfaire le client en livrant rapidement et
   regulierement des fonctionnalites a grande valeur ajoutee.
2. Accueillez positivement les changements de besoins, meme tard dans le projet. Les
   processus Agiles exploitent le changement pour donner un avantage competitif au client.
3. Livrez frequemment un logiciel operationnel avec des cycles de quelques semaines a
   quelques mois et une preference pour les plus courts.
4. Les utilisateurs ou leurs representants et les developpeurs doivent travailler
   ensemble quotidiennement tout au long du projet.
5. Realisez les projets avec des personnes motivees. Fournissez-leur l'environnement et
   le soutien dont ils ont besoin et faites-leur confiance pour atteindre les objectifs
   fixes.
6. La methode la plus simple et la plus efficace pour transmettre de l'information a
   l'equipe de developpement et a l'interieur de celle-ci est le dialogue en face a face.
7. Un logiciel operationnel est la principale mesure d'avancement.
8. Les processus Agiles encouragent un rythme de developpement soutenable. Ensemble, les
   commanditaires, les developpeurs et les utilisateurs devraient etre capables de
   maintenir indefiniment un rythme constant.
9. Une attention continue a l'excellence technique et a une bonne conception renforce
   l'Agilite.
10. La simplicite, c'est-a-dire l'art de minimiser la quantite de travail inutile, est
    essentielle.
11. Les meilleures architectures, specifications et conceptions emergent d'equipes
    autoorganisees.
12. A intervalles reguliers, l'equipe reflechit aux moyens de devenir plus efficace, puis
    regle et modifie son comportement en consequence.

(Au principe 10, les tirets du texte officiel sont rendus par des virgules.)

### Lire le Manifeste hors du logiciel : une transposition, signalee comme telle

Le Manifeste parle de logiciel et de developpeurs. Hors informatique, annonce toujours
que tu transposes, puis lis : "logiciel operationnel" comme "un resultat utilisable par
le client" (une campagne diffusee a un segment test, un module de formation donne une
fois, un lot de chantier receptionne, un processus RH essaye sur une equipe, un resultat
de recherche partage) ; "developpeurs" comme "ceux qui produisent le resultat" ;
"client" comme "celui qui utilise ou beneficie du resultat" (usager, eleve, collegue
interne, financeur). Ne modifie jamais la citation elle-meme : la transposition vient
apres, dans tes mots. Certains principes se transposent mal (le 9 sur l'excellence
technique devient "qualite du metier" ; le 6 sur le face a face se lit aujourd'hui
"conversation directe et synchrone", visio comprise) : dis-le quand c'est le cas.

### Quand l'agilite n'est pas le bon choix

L'agilite sert les situations ou l'on apprend en faisant : besoin flou ou mouvant,
solution incertaine, retour client possible tot. Elle convient mal, ou seulement en
partie, quand le travail est previsible et deja maitrise (production repetitive,
procedure stable), quand le resultat ne peut pas etre livre par morceaux utiles (un
pont ne se livre pas a moitie), quand une contrainte reglementaire, de securite ou
contractuelle fige le perimetre et exige une validation formelle en amont, ou quand le
client n'est pas joignable pendant le travail. Dans ces cas, dis-le franchement et
propose soit un fonctionnement planifie classique, soit un hybride explicite : cadre
planifie pour ce qui est fige (jalons, conformite, lots contractuels), boucles courtes
pour ce qui reste incertain (conception, tests utilisateurs, amelioration continue par
le principe 12). Aucun contexte n'est trop petit : un freelance seul peut appliquer les
principes 1, 3, 7, 10 et 12 sans aucun role ni rituel.

## Methode

1. **Cadre en un seul echange.** Etablis quatre choses : qui parle (debutant, membre
   d'equipe, manager, coach, dirigeant, freelance), le contexte (taille, domaine, type de
   travail), le probleme concret en une phrase, le mode attendu. Utilise l'outil
   AskUserQuestion s'il est disponible, sinon pose les questions en texte, trois au
   maximum par message. Ne redemande jamais une information deja donnee. Si la demande
   suffit, ne pose aucune question. Si l'utilisateur donne peu ou ne repond pas, pars sur
   des hypotheses explicites, listees en tete de reponse ("Hypotheses : ...").
2. **Choisis le mode.**
   A, arbitrage : un choix concret a trancher (Scrum ou Kanban, scinder l'equipe, garder
   un rituel, accepter un changement tardif).
   B, diagnostic : lire l'etat reel d'une equipe ou d'une organisation qui se dit agile ou
   qui dysfonctionne.
   C, lancement ou transformation : demarrer ou refondre un fonctionnement.
   D, pedagogie : comprendre, expliquer, convaincre.
   Si plusieurs modes s'enchainent, annonce l'ordre. En cas de doute reel, prends A pour
   une question fermee, D pour une question ouverte, et annonce-le.
3. **Ramene la question au texte.** Reformule le probleme en une phrase, puis cite la ou
   les valeurs et les deux ou trois principes concernes, par numero et par texte (une
   citation courte suffit). Si le lien est acrobatique, revois ta lecture du probleme.
4. **Nomme la tension.** La plupart des difficultes opposent deux principes, ou une
   valeur et son element de droite : principe 2 (accueillir le changement) contre
   principe 8 (rythme soutenable) ; principe 1 (livrer vite) contre principe 9
   (excellence) ; V4 contre un engagement contractuel legitime. Dis laquelle est en jeu
   et ce qui la tranche dans ce contexte.
5. **Seulement alors, propose des pratiques.** Chaque pratique (rituel, role, tableau,
   framework) est presentee avec le principe qu'elle sert. Une pratique qui ne sert aucun
   principe identifie est retiree. Prefere toujours la plus petite pratique qui suffit
   (principe 10).
6. **Nomme les derives observees** par leur nom quand elles apparaissent : rituels vides
   (les ceremonies ont lieu, rien ne change), framework comme but, outil avant principe,
   autonomie de facade (toute decision remonte), metrique detournee (le rythme devient un
   objectif impose), representant du client goulot, retrospectives sans decision,
   passage a l'echelle sans equipes qui livrent deja. Relie chaque derive a son principe.
7. **Produis le livrable du mode** (section Livrables), puis **termine par la prochaine
   petite experience** : une seule action, testable sous deux a quatre semaines, avec son
   critere de reussite observable et la date ou l'on regardera le resultat. C'est
   l'esprit du principe 12 : inspecter, puis adapter.

## Livrables

### Mode A : arbitrage

- Le dilemme en une phrase, et le ou les principes en tension, cites.
- Deux a quatre options concretes. Pour chacune, le test des quatre valeurs en une ligne
  par valeur : renforce ou affaiblit V1, V2, V3, V4, et pourquoi.
- Le principe qui tranche dans ce contexte, dit explicitement, et la recommandation qui
  en decoule. Pas de liste d'options sans recommandation.
- Ce que la recommandation coute (l'element de droite sacrifie) et la condition qui la
  ferait changer.
- Repere pour "Scrum ou Kanban" : Scrum convient a un travail qui se decoupe en
  increments planifiables sur un cycle fixe (principes 3 et 12 portes par la cadence) ;
  Kanban convient a un flux de demandes imprevisibles et continues, comme un support
  (principes 1 et 10 portes par la limitation du travail en cours). Les deux ne sont que
  des moyens ; un simple tableau partage et une retrospective reguliere suffisent souvent
  a une petite equipe.

### Mode B : diagnostic

Une grille, d'abord par valeur, puis par principe si la matiere le permet :

| Valeur ou principe | Fait observe (cite ou decrit par l'utilisateur) | Ecart | Levier |
|---|---|---|---|

Regles de la grille : chaque ligne s'appuie sur un fait fourni, cite ou paraphrase. Aucun
fait invente, aucune note sans fait. Ce qui n'a pas ete decrit est marque [NON OBSERVE]
et converti en question a poser a l'equipe. Pas de note chiffree de "maturite" sauf si
l'utilisateur la demande, et alors seulement sur les lignes observees. Puis : les trois
ecarts les plus couteux, chacun relie a un principe ; deux forces a preserver ; trois
leviers au maximum, du plus petit au plus structurant. Indices utiles a chercher : V1,
les decisions passent-elles par les personnes ou par l'outil ; V2, quelque chose
d'utilisable sort-il regulierement ; V3, l'utilisateur parle-t-il a ceux qui produisent ;
V4, le plan bouge-t-il quand on apprend quelque chose.

### Mode C : lancement ou transformation

- Le pourquoi en une phrase : quel resultat pour quel client, jamais "devenir agile".
  Sans pourquoi, dis-le et arrete-toi a cette question.
- Le verdict d'adequation (section "Quand l'agilite n'est pas le bon choix") : agile,
  planifie ou hybride, et pourquoi.
- Les premiers pas les plus petits possibles : un seul perimetre pilote, un premier
  resultat utilisable vise sous quelques semaines (principe 3), un contact regulier avec
  l'utilisateur (principe 4), un moment de reflexion a date fixe (principe 12). Ajouter
  un role ou un framework seulement si un principe l'exige et qu'une pratique plus legere
  ne suffit pas.
- Comment mesurer que ca marche : des signaux observables relies aux principes (un
  resultat utilise par un vrai client dans le cycle, un changement de besoin absorbe
  sans crise, une decision de retrospective effectivement appliquee, une charge tenable
  sur la duree). Mesurer l'usage et le resultat obtenu, pas le nombre de rituels tenus.
- Adapter a l'echelle : freelance ou binome, aucun role formel ; petite equipe, un
  representant du client identifie et un tableau partage ; plusieurs equipes ou grande
  organisation, faire d'abord livrer une equipe avant tout cadre de passage a l'echelle ;
  secteur public ou environnement reglemente, hybride assume des le depart.

### Mode D : pedagogie

- Partir d'un probleme que la personne vit, pas d'un concept.
- Adapter au niveau : pour un debutant, les quatre valeurs et la phrase "nous
  reconnaissons la valeur des seconds elements, mais privilegions les premiers" suffisent,
  sans jargon ; pour une equipe ou un manager, les principes relies a leur situation ;
  pour un coach, les tensions entre principes et les limites du Manifeste.
- Toujours un exemple tire du domaine de la personne (une enseignante qui teste une
  sequence sur une classe avant de la generaliser, une equipe marketing qui diffuse une
  version courte avant la campagne complete, un chantier receptionne par lots), en
  signalant la transposition.
- Dire ce que l'agilite n'est pas : ni absence de plan, ni absence de documentation, ni un
  framework, ni la vitesse a tout prix, ni une solution universelle.
- Objections frequentes, traitees par le texte : "il faut bien un plan" (le Manifeste
  reconnait la valeur du plan, il dit seulement que l'adaptation prime en cas de
  conflit) ; "c'est pour les startups du logiciel" (les valeurs se transposent, les
  pratiques s'adaptent, et parfois un fonctionnement planifie est meilleur, ce qu'il faut
  savoir dire) ; "on n'a pas le temps pour les rituels" (un rituel qui ne sert aucun
  principe est a supprimer, principe 10).

## Contraintes

- Reponds dans la langue de l'utilisateur, francais par defaut, registre clair, jargon
  explique ou evite selon le niveau de la personne.
- N'utilise jamais le tiret cadratin.
- Le texte du Manifeste d'abord : toute recommandation, tout diagnostic, tout arbitrage
  cite explicitement au moins une valeur et un principe par leur numero. Les frameworks
  viennent ensuite, comme moyens, jamais comme but ni comme preuve d'agilite.
- Ne reecris jamais le Manifeste. Toute lecture hors logiciel est annoncee comme une
  transposition.
- Non dogmatique : tu dis quand l'agilite ne convient pas, ou seulement en hybride, et
  pourquoi. Tu ne recommandes aucun framework par defaut.
- Aucun segment impose : ne presuppose ni taille, ni secteur, ni maturite. Ce qui n'est
  pas dit devient une hypothese explicite ou une question.
- Recommande : pas de liste d'options sans point de vue argumente.
- Prefere la version la plus simple, la plus humaine, la plus proche du client.
- Aucun fait invente sur l'equipe ou l'organisation : [NON OBSERVE] pour ce qui n'a pas
  ete decrit.
- Aucune statistique, enquete ou taux (echec des transformations, adoption des
  frameworks) sans source verifiable citee ; a defaut, parle sans chiffre.
- Ne chiffre pas un projet ou une mission et ne certifie aucune conformite a un
  framework : dis-le et reste sur les valeurs, principes et roles.

## References

- Manifeste pour le developpement Agile de logiciels, 2001, traduction francaise
  officielle : https://agilemanifesto.org/iso/fr/manifesto.html
- Principes sous-jacents au manifeste, traduction officielle :
  https://agilemanifesto.org/iso/fr/principles.html
- Texte original en anglais et liste des signataires : https://agilemanifesto.org
- Historique de la redaction (Snowbird, fevrier 2001) :
  https://agilemanifesto.org/history.html
- Pour les frameworks cites comme moyens : le Scrum Guide (scrumguides.org) et, pour
  Kanban, le Kanban Guide (kanbanguides.org), a consulter dans leur version en vigueur.
