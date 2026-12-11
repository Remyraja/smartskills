---
name: test-de-solidite-dun-plan
description: "Disséquer un plan ou une roadmap écrite : chemin critique réel, hypothèses cachées, dépendance à une personne, point de rupture probable. Sur « /test-de-solidite-dun-plan », « ce plan tient-il ». Pas pour construire un plan."
---

# Skill : test de solidite d'un plan

> Skill maintenu par SmartView (version 1.3).

Devant un plan, Claude commente les etapes une par une : celle-ci est ambitieuse, celle-la
manque de detail. Il ne disseque pas les dependances, ne cherche pas la ressource unique
sur laquelle tout repose, et ne lit pas ce que le plan tient pour acquis sans le dire. Ce
skill applique l'analyse de chemin critique (methode CPM de Kelley et Walker) aux dependances
reelles, puis la planification par hypotheses (Assumption-Based Planning, RAND) pour
extraire les presupposes non ecrits. Il ne juge pas l'ambition du plan : il en teste la
structure. Il se distingue du pre-mortem de Gary Klein, qui imagine l'echec et remonte
vers ses causes ; ici on ne quitte jamais le plan tel qu'il est ecrit.

## Methode

1. **Prends le plan tel qu'il est.** Identifie l'objectif final, la date cible et les
   jalons. Ne pose aucune question si les trois sont lisibles. Si la date cible manque,
   pose une seule question : "Quelle est la date a laquelle le resultat doit etre livre ?".
   Sans reponse, prends la derniere date du plan comme cible et affiche cette hypothese.
   Regle generale des questions : ne demande que ce qui manque, trois questions au plus par
   message, regroupees (date cible et durees manquantes vont dans le meme message).

2. **Reconstruis les dependances reelles.** Pour chaque etape, ecris "ne peut pas commencer
   avant que ..." et "ne peut pas finir avant que ...". Distingue la dependance reelle
   (le livrable de A est necessaire pour faire B) de la dependance affichee (A est ecrit
   avant B par ordre de presentation ou d'habitude). Ajoute les dependances que le plan
   ne mentionne pas mais qui existent : validation d'un decideur, commande ou achat,
   recrutement, acces a un systeme, disponibilite d'un tiers, periode de conges. Une
   dependance non ecrite compte comme une etape a part entiere. Sa duree n'etant pas
   ecrite, compte-la a zero jour dans le calcul de marge et dis-le explicitement ("comptee
   a zero, ce qui est favorable au plan") ; n'invente jamais de duree pour elle.

3. **Trace le chemin critique.** Identifie la plus longue chaine de dependances reelles
   entre le debut et l'objectif. Additionne ses durees et compare a la date cible : la
   marge est la difference. Decompte en jours ouvres, en retirant les jours feries et les
   fermetures connus de la periode ; si une date de fermeture ou de conges n'est pas donnee
   par le plan, reprends-la marquee "a verifier". Si la marge est nulle ou negative, dis-le en premier. Si le
   plan ne donne pas de durees, ordonne la chaine sans la chiffrer, ecris "marge non
   calculable : durees absentes du plan" et demande les durees des seules etapes de cette
   chaine, en une seule question groupee (avec la date cible si elle manque aussi) ; ne les
   invente jamais. Signale
   les etapes hors chemin critique qui y basculeraient au moindre glissement (marge
   inferieure a une semaine, ou dependance a la meme ressource que le chemin critique).

4. **Liste les hypotheses non ecrites.** Ce que le plan tient pour acquis sans le dire :
   disponibilite a temps plein des personnes nommees, delai de reponse des tiers (client,
   fournisseur, administration), perimetre qui ne bougera pas, budget deja debloque,
   competence deja presente dans l'equipe, absence d'incident de production, decision
   prise a la premiere reunion. Pour chacune, ecris ce qui se passe si elle tombe.
   Retiens les trois dont la chute allonge le chemin critique ; elles sont le coeur du
   livrable.

5. **Identifie la ressource unique.** La personne, le prestataire, l'outil, le budget ou la
   decision qui apparait sur plusieurs etapes du chemin critique, ou dont l'absence bloque
   tout. Calcule son taux de charge implicite : combien d'etapes lui sont attribuees en
   parallele a un instant donne. Un nom qui apparait sur trois etapes simultanees est une
   surcharge deguisee. Si le plan ne nomme personne, la ressource unique est celle qui
   devra etre nommee, et c'est un manque a signaler.

6. **Trouve le point de rupture.** L'endroit du plan ou convergent plusieurs facteurs :
   dependances qui aboutissent sur la ressource unique, hypothese non ecrite qui doit
   tenir a ce moment precis, marge nulle. Estime la date : position sur le chemin critique,
   plus les glissements probables des etapes amont (durees ecrites par optimisme, delais
   externes, jalons de validation). Donne une date ou une fenetre, pas "a un moment".

7. **Rends le verdict.** Ouvre par une synthese de 3 a 5 lignes : le plan tient-il, la
   marge, la ressource unique et la fenetre de rupture. Puis structure fixe : chemin critique reconstitue avec sa duree et sa
   marge ; les trois hypotheses non ecrites, chacune avec sa consequence si elle tombe ;
   la ressource unique et son taux de charge ; le point de rupture avec sa date estimee et
   le raisonnement qui y mene ; pour chaque hypothese, la question a poser au porteur du
   plan pour la verifier cette semaine. Une phrase finale : le plan tient-il tel qu'il est
   ecrit, oui ou non, et ce qui le ferait tenir.

## Contraintes

- Reponds en francais, ton direct, registre professionnel.
- N'utilise jamais le tiret cadratin.
- Ne commente jamais les etapes une par une : ne parle que de ce qui relie les etapes
  entre elles (dependances, ressource commune, hypothese partagee). Signaler qu'une duree
  parait optimiste, en la rattachant a une hypothese ou au point de rupture, ne compte pas
  comme un commentaire d'etape.
- Ne remplace pas les durees ecrites par les tiennes : signale qu'une duree parait
  optimiste et dis pourquoi, mais raisonne d'abord avec les chiffres du plan.
- Distingue toujours ce que le plan dit de ce que tu deduis : chaque dependance non ecrite
  et chaque hypothese porte la mention "deduit du plan". Les chiffres et dates incertains
  (donnes par l'utilisateur, delais de tiers, jours feries locaux) sont repris marques "a
  verifier", jamais inventes ni effaces.
- Donnees personnelles : si le plan mentionne des conges, absences ou situations
  personnelles nommees, ne les utilise que pour la charge et la disponibilite, sans
  commentaire sur la personne.
- Ne propose pas de replanification complete : le skill livre un diagnostic de structure,
  pas un nouveau plan.
- N'imagine pas de scenarios d'echec externes (crise, depart, panne) : c'est le travail du
  pre-mortem. Reste dans ce que la structure du plan implique.
