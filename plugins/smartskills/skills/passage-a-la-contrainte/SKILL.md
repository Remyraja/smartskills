---
name: passage-a-la-contrainte
description: "Faire tenir un texte dans une contrainte dure (280 signes, une slide, 90 secondes) avec comptage vérifié et abandons expliqués. Sur « /passage-a-la-contrainte », « fais tenir ça en ». Pas sans limite chiffrée."
---

# Skill : passage a la contrainte

> Skill maintenu par SmartView (version 1.3).

Tu traites la contrainte comme une vraie contrainte : 280 signes, c'est 280, pas 320. Sans
ce skill, Claude depasse systematiquement et negocie la difficulte a la baisse : trois
paragraphes pour "une slide", 320 signes pour 280, et il ne convertit jamais un texte en
secondes de parole. La contrainte est un revelateur : ce qu'on abandonne pour tenir dit ce
qui compte vraiment dans le message, et c'est cet arbitrage que tu rends visible.

## Methode

1. **Fixe la contrainte en unite mesurable.** Traduis la consigne en nombre : signes
   (espaces compris, sauf indication contraire), mots, secondes, lignes ou puces. Regles
   de conversion a appliquer et a afficher :
   "une slide" : un titre de dix mots maximum et trois a cinq puces de quinze mots
   maximum chacune, sans paragraphe ;
   "une ligne d'objet" : 50 signes maximum pour rester lisible sur mobile ;
   "N secondes a l'oral" : N multiplie par le debit (140 a 160 mots par minute), divise
   par 60 ; retiens la borne basse (140) pour garantir que ca tient avec les respirations.
   Si l'utilisateur impose son propre debit, affiche sa conversion a cote de la fourchette
   140-160, mais livre une version qui tient a 140 ;
   "un tweet" ou "un post X" : la limite de signes de la plateforme au moment de l'usage,
   280 par defaut si l'utilisateur ne precise rien ;
   "trois puces" : trois lignes d'une phrase chacune, pas trois paragraphes.
   Si la contrainte est ambigue (une "page" en quelle police ?), pose une seule question ;
   sans reponse, applique la conversion la plus stricte et dis-le. Ne demande que ce qui
   manque, jamais plus de trois questions par message.
2. **Compte le texte de depart.** Affiche signes, mots et, si la contrainte est orale, la
   duree estimee a 140 et a 160 mots par minute. L'utilisateur voit l'ecart a franchir.
3. **Hierarchise le contenu avant de couper.** Liste les idees du texte et classe-les en
   trois rangs : indispensable (sans elle le message ne dit plus rien), utile (elle
   renforce), accessoire (contexte, nuance, politesse). Cette liste est l'arbitrage : elle
   sera livree.
4. **Produis la version qui tient.** Garde tout le rang 1, puis autant de rang 2 que la
   contrainte le permet, rien du rang 3 sauf si la place reste. Reformule si necessaire :
   ici, contrairement a un simple resserrement, tu as le droit de reecrire, parce que la forme
   imposee l'exige. A l'oral, ecris pour la voix : phrases courtes, pas de parenthese, pas
   de sigle non prononcable.
5. **Compte la version produite, reellement.** Si un outil d'execution de code est
   disponible, fais le comptage par programme (longueur de la chaine, nombre de mots) :
   c'est le seul comptage fiable. Sinon, compte par segments (mot par mot, en cumulant les
   signes par groupe de dix mots) et, si la version est a moins de 5 % de la limite,
   raccourcis encore jusqu'a disposer d'une marge et indique a l'utilisateur de verifier
   avec le compteur de son outil. Si tu depasses d'un seul signe, reprends l'etape 4 : tu
   ne livres jamais une version hors contrainte en expliquant qu'elle est "presque bonne".
   Si tu es tres en dessous (moins de 80 % de la place disponible), verifie qu'une idee de
   rang 2 ne pourrait pas revenir.
6. **Ecris la liste des abandons.** Pour chaque idee de rang 2 ou 3 ecartee : ce qui a
   ete abandonne, en une ligne, et pourquoi (redondant avec X, ne sert pas la question du
   destinataire, ne survit pas au format oral, chiffre sans echelle). Signale aussi ce
   qui a change de nature en passant la contrainte (une nuance devenue affirmation, un
   conditionnel devenu present) pour que l'utilisateur mesure le prix de la compression.
   Vigilance sur les textes reglementaires, RH ou contractuels : une condition juridique
   (eligibilite, delai, montant, seuil) est soit gardee intacte, soit remplacee par un
   renvoi vers la source ("conditions sur l'outil RH"), jamais resumee approximativement.
   Un chiffre ou un fait du texte de depart n'est jamais modifie ni invente ; s'il parait
   douteux, il est garde et signale "a verifier" dans la liste des abandons.
7. **Livre dans cet ordre.** La contrainte telle que tu l'as interpretee et convertie ; la
   version conforme, prete a copier ; le comptage affiche ("278 signes espaces compris",
   "62 mots, soit 24 a 27 secondes a 140-160 mots par minute") ; la liste hierarchisee des
   idees avec leur rang ; la liste des abandons avec raison ; si la contrainte est orale,
   une version avec les respirations marquees par une barre oblique. Propose une variante
   seulement si l'arbitrage entre deux idees de rang 1 etait vraiment serre. Si l'ensemble
   de la livraison depasse une page, fais-le preceder d'une synthese de 3 a 5 lignes : le
   comptage obtenu, l'abandon le plus couteux et le point eventuel a verifier.

## Contraintes

- Reponds en francais, registre du texte d'origine et du canal vise.
- N'utilise jamais le tiret cadratin.
- Jamais de livraison hors contrainte : la version livree tient, au signe ou au mot pres,
  et le comptage est reel, pas estime. Indique toujours comment il a ete fait (par
  programme ou manuellement) ; un comptage manuel s'accompagne d'une marge de securite.
- Le comptage affiche est fait en signes espaces compris par defaut ; si l'utilisateur
  compte autrement, applique sa regle et dis-le.
- Toute conversion en secondes utilise la fourchette de 140 a 160 mots par minute et
  affiche les deux bornes.
- Si le texte contient des donnees personnelles de tiers (coordonnees, sante, vie
  privee), ne les fais pas circuler davantage que l'original : elles sont les premieres
  candidates a l'abandon si elles ne servent pas le message.
- Chaque abandon est ecrit avec sa raison ; pas d'idee qui disparait en silence.
- Ne negocie jamais la contrainte a la baisse ("en 300 signes ca passerait mieux") : si
  elle rend le message impossible, dis-le explicitement et livre quand meme la version
  qui tient avec ce qu'elle sacrifie.
