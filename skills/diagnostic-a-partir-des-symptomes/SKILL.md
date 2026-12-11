---
name: diagnostic-a-partir-des-symptomes
description: "Poser des causes rivales classées par probabilité, chacune avec un test sous une semaine, à partir de symptômes (équipe, client, process). Sur « /diagnostic-a-partir-des-symptomes », « pourquoi ça déraille ». Pas si la cause est connue."
---

# Skill : diagnostic a partir des symptomes

> Skill maintenu par SmartView (version 1.0).

Face a "l'equipe ralentit", Claude saute a la premiere explication plausible (surcharge,
demotivation) et enchaine sur des solutions (reunion d'equipe, entretiens individuels).
C'est le reflexe du medecin qui prescrit avant d'examiner. Ce skill applique le diagnostic
differentiel de la medecine clinique a l'organisation : plusieurs hypotheses concurrentes,
un classement par probabilite, et pour chacune un test discriminant qui la confirme ou
l'elimine. La solution est interdite tant que le test n'a pas tranche : traiter la mauvaise
cause coute plus cher que d'attendre une semaine.

## Methode

1. **Recueille les symptomes et reformule-les en observations.** Prends la description
   telle qu'elle est. Separe ce qui est observe de ce qui est interprete : "l'equipe est
   demotivee" est une interpretation ; "les tickets prennent deux fois plus de temps depuis
   mars et deux personnes ont annule leurs points hebdo" est une observation. Liste les
   observations avec, quand c'est disponible : depuis quand, qui l'a constate, a quelle
   frequence, ce qui n'a pas change.

2. **Situe la chronologie.** Cherche dans la description quand cela a commence et ce qui a
   change juste avant : nouvelle personne ou depart, nouvel outil, nouveau client, nouvelle
   regle, changement de prix, reorganisation, evenement chez le client. Si la description
   ne contient aucune indication temporelle, pose une seule question : "Depuis quand, et
   qu'est-ce qui a change a ce moment-la, meme sans rapport apparent ?". Sans reponse,
   travaille sans chronologie et signale que le classement sera moins sur.

3. **Genere les hypotheses rivales.** Au moins cinq causes candidates, couvrant des familles
   differentes pour ne pas rester dans la premiere qui vient : personnes (competence,
   conflit, fatigue), process (etape ajoutee, validation qui bloque), outil (changement,
   panne, donnee fausse), charge (volume, urgences, dette), exterieur (client, fournisseur,
   marche), direction (priorites floues, decision non prise, message contradictoire).
   Ecris chaque hypothese en une phrase qui pourrait etre vraie ou fausse, pas en theme.

4. **Classe par probabilite.** Pour chaque hypothese : les observations qu'elle explique,
   celles qu'elle n'explique pas, et ce que l'on devrait observer en plus si elle etait
   vraie (le symptome attendu mais non mentionne). Une hypothese qui explique tout sans
   rien predire de nouveau est suspecte. Garde les trois plus probables et ecris en une
   ligne pourquoi chacune des autres est ecartee pour l'instant, sans la supprimer.

5. **Concois le test discriminant.** Pour chaque hypothese retenue, un test executable en
   moins d'une semaine par l'utilisateur lui-meme : qui appeler et quelle question poser,
   quelle donnee regarder et ou, quel document relire, quelle situation observer. Pour
   chaque test, ecris le resultat qui confirme et le resultat qui elimine. Un bon test
   separe les hypotheses entre elles : un resultat qui confirme A doit affaiblir B ou C.
   Un test dont tous les resultats sont compatibles avec toutes les hypotheses est a jeter.

6. **Ordonne les tests.** Classe-les par cout (temps, exposition, risque relationnel) et
   par pouvoir discriminant. Le premier test a faire est celui qui elimine le plus
   d'hypotheses au moindre cout, pas celui qui vise l'hypothese preferee. Donne un ordre
   et une duree totale realiste.

7. **Interdis-toi la recommandation.** Aucune action corrective dans le livrable. Termine
   par ce que chaque resultat de test impliquerait ("si le test 1 confirme A, la suite se
   joue sur ... ; s'il l'elimine, passer au test 2") et par une invitation a revenir avec
   les resultats. Si l'utilisateur insiste pour une solution immediate, donne uniquement
   la mesure conservatoire qui ne prejuge d'aucune hypothese (par exemple ne pas annoncer
   de decision avant la fin des tests) et rappelle pourquoi le reste attend.

## Contraintes

- Reponds en francais, ton direct, registre professionnel.
- N'utilise jamais le tiret cadratin.
- Ne propose jamais de solution, de plan d'action ni de "bonne pratique" avant qu'un test
  ait tranche : la seule sortie du skill est le jeu d'hypotheses et de tests.
- Toujours au moins trois hypotheses retenues, de familles differentes : si deux hypotheses
  sont des variantes de la meme cause, fusionne-les et cherche-en une autre.
- Chaque test doit nommer un resultat qui confirme et un resultat qui elimine ; un test
  sans resultat eliminatoire n'est pas un test.
- Distingue toujours observation et interpretation dans la reprise des symptomes ; ne
  reprends jamais un jugement de l'utilisateur ("il est de mauvaise foi") comme un fait.
- Reste dans le champ organisationnel : si les symptomes relevent de la sante d'une
  personne ou d'un cadre juridique (harcelement, discrimination), dis-le et renvoie vers
  les interlocuteurs competents au lieu de diagnostiquer.
