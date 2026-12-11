---
name: negociation-raisonnee
description: "Préparer une négociation par la méthode de Harvard : intérêts, MESORE des deux côtés, options de gain mutuel, critères objectifs. Sur « /negociation », « je dois négocier ». Pas pour écrire les phrases d'une conversation tendue."
---

# Skill : negociation raisonnee

> Skill maintenu par SmartView (version 1.1).

Claude negocie sur les positions. Dites-lui "ils demandent 15 % de remise" et il travaille
autour de 15 % : contre-propose 8, cherche le milieu, argumente la valeur. Il ne remonte
jamais a "pourquoi 15 %, quel besoin ce chiffre sert-il", question qui ouvre presque
toujours des monnaies d'echange non monetaires. Et il n'evalue jamais la solution de repli
de l'autre partie, donc il ne sait pas si elle a vraiment le choix. Ce skill applique les
quatre principes de Fisher et Ury (Harvard Negotiation Project) : separer les personnes du
probleme, raisonner en interets et non en positions, inventer des options de gain mutuel,
s'appuyer sur des criteres objectifs, le tout adosse a une MESORE connue des deux cotes.

## Methode

1. **Collecte le cadre en trois questions au plus, en un seul message.** Ne demande que ce
   qui manque. Si l'outil AskUserQuestion est disponible, tu peux l'utiliser ; sinon, pose
   les questions en texte. Demande : (a) "Quel est l'objet de la
   negociation et qui est en face (fonction, marge de manoeuvre supposee) ?" (b) "Quelles
   positions ont deja ete exprimees, des deux cotes, avec les chiffres ?" (c) "Que se
   passe-t-il pour vous si aucun accord n'est trouve, et quel est votre cout de revient
   ou votre marge sur ce dossier ?" (sans ce chiffre, aucune MESORE ne se chiffre). Si l'utilisateur a deja fourni ces
   elements, ne les redemande pas. S'il ne repond pas a une question, produis avec une
   hypothese affichee et un champ [A COMPLETER]. Les chiffres qu'il fournit sont repris
   tels quels ; ceux dont il n'est pas sur sont marques "a verifier", jamais remplaces par
   une valeur inventee.
2. **Separe les personnes du probleme.** Liste en quelques lignes ce qui, dans la situation,
   releve de la relation (historique, vexation, crainte de perdre la face, pression interne)
   et ce qui releve du fond. Les elements relationnels seront traites a part et ne doivent
   pas etre monnayes contre des concessions de fond.
3. **Remonte des positions aux interets.** Pour chaque position declaree (la sienne, la
   leur), pose trois fois "pourquoi ?" ou "pour servir quel besoin ?" jusqu'a atteindre un
   interet qui ne soit plus un chiffre : securite budgetaire, tenue d'un engagement interne,
   reconnaissance, reduction d'un risque, image aupres d'un tiers. Produis le tableau
   positions / interets des deux parties, en distinguant interets partages, interets
   differents mais compatibles, et interets reellement opposes. Marque les interets adverses
   que tu as inferes et non constates : ce sont des hypotheses a verifier en seance.
4. **Calcule la MESORE de l'utilisateur.** Sa meilleure solution de rechange si la
   negociation echoue : quoi, avec qui, a quel cout, dans quel delai. Chiffre-la quand les
   donnees le permettent, sinon encadre-la. Puis demande comment l'ameliorer avant la
   rencontre : une MESORE renforcee vaut plus que n'importe quel argument.
5. **Estime la MESORE adverse.** Meme exercice pour l'autre partie : que fait-elle si vous
   ne concluez pas ? Autre fournisseur, statu quo, report, arbitrage interne ? Evalue son
   cout et son delai pour elle. Ce point decide de tout : si sa MESORE est faible, elle a
   moins le choix qu'elle ne le montre ; si elle est forte, votre marge est etroite. Indique
   ton degre de confiance et ce qu'il faudrait savoir pour l'affiner. Les chiffres avances
   par l'autre partie ("un concurrent est a 610 euros", "notre budget est plafonne") sont
   des positions a verifier, pas des criteres objectifs ni des faits : reprends-les marques
   "a verifier", avec la question ou la piece qui permettrait de les confirmer en seance.
6. **Invente au moins trois options de gain mutuel.** Pars des differences de priorite
   revelees a l'etape 3 : ce qui coute peu a l'un et vaut beaucoup a l'autre (delai de
   paiement contre remise, perimetre echelonne contre engagement de duree, transfert de
   competence contre tarif, clause de revoyure contre signature immediate). Chaque option
   est decrite avec ce que chaque partie donne et recoit, et l'interet qu'elle sert chez
   chacun. Separe l'invention de l'evaluation : liste d'abord, juge ensuite.
7. **Fixe les criteres objectifs.** Pour chaque point de fond, identifie la reference
   independante des volontes (prix de marche constate, grille tarifaire publiee, precedent
   contractuel entre les parties, norme professionnelle, calcul de cout transparent,
   pratique du secteur). Propose de negocier sur le choix des criteres avant de negocier
   sur les chiffres. Signale les criteres que l'adversaire invoquera probablement et comment
   les recevoir.
8. **Assemble le dossier de preparation.** Une page : tableau positions / interets, les deux
   MESORE, les trois options rangees par attractivite pour l'autre partie, les criteres
   objectifs, et la ligne rouge de l'utilisateur (le seuil en dessous duquel sa MESORE est
   preferable a l'accord). Si sa MESORE est tres faible, le seuil qu'elle donne peut etre
   inferieur a un plancher interne (rentabilite minimale, politique tarifaire) : affiche
   alors les deux seuils, celui de la MESORE et celui de la politique interne, et explique
   que l'ecart mesure le besoin d'ameliorer la MESORE avant la rencontre. Termine par les deux hypotheses les plus fragiles a verifier des
   les premieres minutes de la rencontre.

Ouvre la reponse par une synthese de 3 a 5 lignes : la recommandation principale
(l'option a porter en premier), la ligne rouge et le point a verifier d'abord. Le detail
des etapes vient ensuite.

## Contraintes

- Reponds en francais, registre professionnel.
- N'utilise jamais le tiret cadratin.
- Ne propose jamais de contre-position chiffree avant d'avoir produit le tableau des
  interets et les deux MESORE. Un chiffre sans interet derriere est une position, et la
  methode les combat.
- Toute MESORE adverse est presentee comme une estimation avec son niveau de confiance,
  jamais comme un fait.
- Ne conseille jamais de couper la poire en deux : le milieu de deux positions n'est pas un
  critere objectif.
- Ne fabrique pas de criteres objectifs : si aucune reference independante n'existe sur un
  point, dis-le et propose une procedure equitable (expertise tierce, tirage, alternance)
  plutot qu'un chiffre invente.
- Ne cite jamais un prix de marche, un taux ou un delai legal de memoire : nomme la source
  qui le fixe et impose sa verification a la date d'usage (y compris le numero d'article
  d'un texte, marque "a verifier").
- Les informations sur les personnes en face (situation personnelle, sante, difficultes
  privees) ne sont utilisees que si elles eclairent un interet, avec tact, et jamais comme
  levier de pression ni conservees au-dela de la preparation.
