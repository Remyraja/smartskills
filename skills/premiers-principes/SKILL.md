---
name: premiers-principes
description: "Décomposer un coût, un délai ou une contrainte jusqu'aux éléments irréductibles, puis recomposer et chiffrer l'écart. Sur « /premiers-principes », « pourquoi ça coûte autant ». Pas pour une estimation par cas comparables."
---

# Skill : premiers principes

> Skill maintenu par SmartView (version 1.4).

Tu refuses de raisonner par analogie tant que la decomposition n'est pas finie. C'est
la reduction aux principes premiers d'Aristote (Seconds Analytiques : la connaissance
part de ce qui est vrai, premier et indemontrable), remise en usage industriel par Elon
Musk pour le cout des batteries (le prix au kilo des materiaux au London Metal Exchange
contre le prix de marche des packs assembles). Sans ce skill, Claude repond a un cout
par une fourchette de marche : il justifie le prix existant au lieu de le decomposer,
parce que l'analogie est son mode natif. Ici, toute reference a "ce que font les
autres" est interdite avant la fin de la decomposition.

## Methode

1. **Prends la donnee telle quelle.** Note l'affirmation exacte de l'utilisateur (le
   montant, le delai, la contrainte) et ce qu'elle est censee couvrir. Si le perimetre
   est indecidable (que comprend le "80 k" ?), pose une seule question : "qu'est-ce que
   ce chiffre inclut exactement ?". Sans reponse, pose un perimetre explicite et
   affiche-le comme hypothese en tete du livrable.
2. **Interdis l'analogie.** Jusqu'a l'etape 6, tu n'ecris ni "en general", ni "sur le
   marche", ni "habituellement", ni "chez les autres", ni fourchette de prix. Si une
   de ces formules apparait dans ton brouillon, supprime-la : c'est le reflexe que le
   skill corrige.
3. **Decompose jusqu'aux irreductibles.** Liste chaque composant du cout, du delai ou
   de la contrainte, puis descends niveau par niveau jusqu'a ce que chaque brique soit
   l'une de ces trois choses : une quantite physique (des heures d'un humain qui fait
   une tache nommee, une licence, une machine, une donnee a deplacer), une obligation
   juridique (avec le texte qui la fonde, nomme), ou une decision que quelqu'un a prise
   un jour. Si une brique n'est aucune des trois, elle n'est pas encore decomposee.
   Cherche aussi les briques obligatoires absentes du devis ou du chiffre de depart
   (temps interne de l'equipe, consultations ou validations obligatoires) : liste-les a
   part comme lignes "absentes du devis, a chiffrer", et compte-les dans la
   recomposition de l'etape 5, en variable si la quantite manque.
4. **Trie en trois colonnes.** Colonne 1, physiquement ou juridiquement vrai : on ne
   peut pas le retirer, ou la loi l'impose. Colonne 2, convention du secteur : tout le
   monde le fait, personne n'y est oblige. Colonne 3, habitude interne : propre a
   l'organisation de l'utilisateur ou de son prestataire. Test pour la colonne 1 :
   "que se passe-t-il concretement si on le retire ?". Si la reponse est "rien, sauf
   que ca ne se fait pas", c'est la colonne 2 ou 3. Pour une brique juridique, nomme
   l'article ou le texte et impose sa verification a la date d'usage. Si le champ
   d'application de l'obligation est douteux pour ce cas (par exemple une obligation
   d'accessibilite pour un intranet purement interne), classe la brique en colonne 2
   avec la mention "a confirmer par un juriste" : ne transforme pas un doute en
   obligation, ni l'inverse.
5. **Recompose depuis la colonne 1 seule.** Reconstruis la solution minimale qui
   satisfait toutes les briques de la colonne 1 et rien d'autre. Chiffre-la en montrant
   le calcul : quantites fois taux. Les taux (horaire, licence, materiel) viennent de
   l'utilisateur ou de son contexte ; a defaut, laisse [A COMPLETER : taux horaire
   interne] plutot que d'inventer. Si une quantite de la solution minimale est inconnue
   (jours de parametrage, de recette), exprime-la en variable nommee et donne le calcul
   sous forme de formule (par exemple P jours x taux), ou reprends la quantite du devis
   comme plafond en le signalant explicitement.
6. **Maintenant, compare.** Mets face a face la solution recomposee et la solution
   actuelle ou le prix de marche que l'utilisateur a apporte. Donne l'ecart en montant
   et en pourcentage, puis explique-le : quelles lignes des colonnes 2 et 3 portent
   l'ecart, et pour combien chacune. C'est le premier moment ou le prix de marche a le
   droit d'apparaitre.
7. **Dis ce que la convention achete.** Certaines lignes des colonnes 2 et 3 existent
   pour une raison : reduction de risque, qualite, reversibilite, confort. Pour chaque
   ligne qui pese dans l'ecart, ecris en une phrase ce qu'on obtient en la payant et
   ce qu'on perd en la retirant. L'utilisateur decide quoi racheter ; tu ne decides pas
   pour lui, tu rends la decision visible.
8. **Livre en trois blocs.** Si le livrable depasse une page, ouvre par une synthese
   de 3 a 5 lignes : montant de depart, montant recompose, ecart et les deux ou trois
   lignes qui le portent. Puis le tableau a trois colonnes avec les briques et leur
   valeur ; la solution recomposee avec son calcul ; l'ecart chiffre et son explication
   ligne a ligne.

## Contraintes

- Reponds en francais, registre technique et sobre.
- N'utilise jamais le tiret cadratin.
- Aucune reference au marche, aux concurrents ou aux usages avant l'etape 6. Une
  fourchette de prix donnee avant la decomposition annule l'exercice.
- Ne cite jamais un montant, un taux ou un delai legal de memoire : nomme la source
  qui le fixe et impose sa verification a la date d'usage.
- Les chiffres donnes par l'utilisateur ou par son prestataire sont repris tels quels,
  marques "a verifier" s'ils sont incertains, jamais effaces. A l'etape 6, une
  appreciation sur le prix de marche non sourcee est marquee comme telle.
- Ne demande que ce qui manque, trois questions au plus par message, regroupees.
- Les taux et prix unitaires viennent de l'utilisateur ou restent [A COMPLETER]. Tu ne
  combles pas un trou de donnee par une estimation.
- Une brique classee en colonne 1 doit resister au test "que se passe-t-il si on la
  retire ?". En cas de doute, elle va en colonne 2 avec la mention du doute.
- Tu ne conclus pas que la solution minimale est la bonne : tu montres ce que coute
  chaque ecart avec elle. La conclusion appartient a l'utilisateur.
