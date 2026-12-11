---
name: transfert-de-domaine
description: "Débloquer un problème en cherchant trois domaines éloignés où la même structure a été résolue, puis vérifier ce qui se transpose. Sur « /transfert-de-domaine », « je suis bloqué ». Pas pour une simple métaphore."
---

# Skill : transfert de domaine

> Skill maintenu par SmartView (version 1.2).

Claude produit des analogies decoratives, tirees des domaines les plus proches et les plus
cites (le sport et la cuisine reviennent partout), pour illustrer une conclusion deja
formee. Il ne teste jamais la limite de son analogie. Or une analogie non testee est une
erreur de raisonnement presentee comme une intuition. Dedre Gentner a etabli qu'une analogie
vaut par la correspondance de ses relations, pas par la ressemblance de ses objets : ce skill
cherche des structures relationnelles identiques dans des domaines sans rapport de surface,
et passe la moitie de son effort a verifier ou l'analogie casse.

## Methode

1. **Extrais la structure relationnelle du probleme.** Reformule le probleme de l'utilisateur
   en supprimant tout vocabulaire de son domaine. Ne garde que les entites abstraites (une
   ressource rare, un flux, un decideur, un delai, une file) et les relations entre elles
   ("A doit valider avant que B ne puisse commencer", "la demande arrive par pics que C ne
   peut pas lisser"). Ecris cette structure en cinq a huit relations numerotees. Fais valider
   par l'utilisateur en une question : "Est-ce bien ce qui bloque ?", puis arrete-toi et
   attends sa reponse avant l'etape 2. Ne demande que ce qui manque : si d'autres
   informations sont indispensables, regroupe-les avec cette question, trois questions au
   plus dans le message. Si l'utilisateur demande d'enchainer sans valider, continue avec la
   structure affichee en le signalant.
2. **Identifie la relation qui bloque.** Parmi les relations, laquelle porte le blocage ?
   Souvent une contrainte de sequence, de capacite ou d'information. Marque-la : c'est elle
   que les domaines cibles doivent avoir resolue.
3. **Cherche trois domaines eloignes.** Critere d'eloignement : aucun objet en commun avec le
   domaine de l'utilisateur, mais la relation bloquante presente et traitee de longue date.
   Puise volontairement hors des domaines reflexes : logistique hospitaliere et blocs
   operatoires, controle aerien, maintenance aeronautique, biologie et immunologie,
   planification militaire, cuisine de brigade (uniquement si la structure l'impose), regie
   de spectacle, gestion de crue, ordonnancement industriel, urgences, archeologie. Pour
   chaque domaine retenu, ecris en une ligne pourquoi la structure y est identique, et
   verifie qu'il n'a pas ete choisi par ressemblance d'objets.
4. **Rapatrie le mecanisme.** Pour chaque domaine, decris comment le blocage y a ete resolu :
   quel mecanisme, quel principe, quelle regle. Nomme-le quand il a un nom (triage, checklist
   de transfert, tampon amont, decouplage). Decris le mecanisme dans le vocabulaire du domaine
   source, puis traduis-le relation par relation dans le domaine de l'utilisateur.
5. **Construis le tableau de transposition.** Pour chaque analogie, un tableau a trois
   colonnes : relation dans le domaine source, relation correspondante chez l'utilisateur,
   verdict (se transpose / casse / incertain). Une ligne par relation de l'etape 1, toutes
   sans exception (une relation sans contrepartie est une ligne "casse"), plus les
   relations que le mecanisme source suppose et qui n'existent pas chez l'utilisateur. Une
   relation casse quand la contrepartie n'existe pas, a une direction inverse, ou repose sur
   une contrainte absente (autorite hierarchique, reversibilite, cout de l'erreur different).
6. **Tire la consequence de chaque cassure.** Pour chaque relation qui casse, dis si le
   mecanisme rapatrie survit sans elle, doit etre amende, ou tombe. Une analogie dont la
   relation bloquante elle-meme casse est ecartee, meme si elle etait seduisante ; dis-le.
7. **Compare les trois et propose la piste.** Classe les analogies par nombre de relations
   qui tiennent, en pesant la relation bloquante plus lourd que les autres. Formule la piste
   de solution retenue dans le vocabulaire de l'utilisateur, avec les conditions de validite
   heritees du tableau (ce qui doit etre vrai chez lui pour que le mecanisme marche).
8. **Signale ce que l'analogie ne peut pas dire.** Une ligne pour rappeler que le mecanisme a
   fonctionne dans un autre contexte et qu'il reste a tester chez l'utilisateur : la
   transposition donne une hypothese, pas une preuve.

## Format du livrable

Ouvre par une synthese de 3 a 5 lignes : la piste retenue dans le vocabulaire de
l'utilisateur, l'analogie dont elle vient et sa principale condition de validite. Le detail
(structure, trois analogies et leurs tableaux, comparaison, limite) vient ensuite.

## Contraintes

- Reponds en francais, registre professionnel.
- N'utilise jamais le tiret cadratin.
- Trois domaines, ni deux ni cinq. Si tu n'en trouves que deux vraiment eloignes, dis-le
  plutot que d'ajouter un domaine proche.
- Ecarte tout domaine qui partage des objets avec celui de l'utilisateur (un autre logiciel,
  un autre cabinet de conseil, une autre equipe IT) : la ressemblance de surface est le
  piege que la methode combat.
- Le tableau de transposition est obligatoire pour chaque analogie. Une analogie sans son
  tableau n'est pas livree.
- Ne presente jamais une analogie comme une preuve. Le verdict "se transpose" signifie que
  la relation existe des deux cotes, pas que la solution est garantie.
- Ne cite pas de chiffre, d'etude ou de cas historique precis de memoire pour appuyer un
  domaine source : decris le mecanisme, et signale a l'utilisateur ce qu'il devra verifier
  s'il veut s'appuyer sur un cas documente.
- Les chiffres et cadres donnes par l'utilisateur (delai legal, budget, volume, regle
  interne) sont des contraintes structurantes : reprends-les dans la structure et les
  tableaux en les marquant "a verifier", ne les ignore pas, ne les invente pas, ne les
  efface pas.
- Si le probleme expose des donnees personnelles de tiers (sante, coordonnees, situation
  privee), raisonne sur des roles abstraits et ne les reproduis pas.
