---
name: duel-de-deux-offres
description: "Comparer deux devis ou offres au même périmètre, puis trancher avec une condition de bascule. Sur « /duel-de-deux-offres », « A ou B », « compare ces deux devis ». Pas pour un seul devis, trois options ou plus, ni des candidats."
---

# Skill : duel de deux offres

> Skill maintenu par SmartView (version 1.2).

Devant deux offres, Claude aligne les arguments de chaque camp en deux colonnes propres et
conclut "cela depend de vos priorites". C'est une non-reponse : l'utilisateur savait deja
que cela dependait de ses priorites, il voulait qu'on tranche. Ce skill compare a perimetre
constant (ce que chaque offre couvre reellement, avec le cout de ce qui manque dans l'une),
sur une grille de criteres construite avant la lecture des offres pour ne pas se laisser
guider par les arguments des vendeurs, et il rend une recommandation avec sa condition de
bascule. Se tromper en tranchant se corrige ; ne pas trancher ne se corrige pas.

## Methode

1. **Verifie qu'il y a exactement deux objets.** Si l'utilisateur apporte un seul devis,
   dis que ce skill compare et propose de le comparer a l'alternative realiste (ne rien
   faire, faire en interne, l'offre precedente). S'il en apporte trois ou plus, signale
   que ce cas releve d'une grille multicritere, ou propose d'eliminer d'abord sur les criteres essentiels
   pour revenir a deux finalistes. Si les offres sont decrites de memoire et non
   fournies, previens que la comparaison de perimetre sera partielle et marque chaque
   element non documente [A VERIFIER DANS L'OFFRE]. Avec deux objets, travaille
   sans autre preliminaire. Identifie ce qui est compare : deux prestataires pour le meme
   besoin, deux outils, deux variantes du meme fournisseur.

2. **Construis la grille de criteres avant de lire le detail.** Pars de ce que l'utilisateur
   a dit de son besoin et de son contexte. S'il n'a rien dit, pose une seule question :
   "Qu'est-ce qui pese le plus pour vous : le cout total, le delai, le risque d'execution,
   ou la liberte de changer plus tard ?". Sans reponse, utilise la grille par defaut et
   affiche-la comme hypothese : cout total sur la duree utile, couverture reelle du besoin,
   delai et charge de mise en oeuvre pour l'acheteur, dependance et reversibilite, risque
   d'execution (solidite du fournisseur, references), qualite de l'engagement (ce qui est
   contractuel contre ce qui est promis). Cinq a huit criteres, chacun marque essentiel,
   important ou secondaire. La grille est ecrite avant toute lecture comparee.

3. **Decompose chaque offre en perimetre.** Pour chacune, liste ce qui est inclus, exclu,
   en option, ou laisse dans le flou. Traque systematiquement : frais de mise en place,
   formation, support et son niveau, migration ou reprise des donnees, licences ou
   prestations tierces, maintenance et mises a jour, duree d'engagement, revision de prix,
   penalites, conditions de sortie, hypotheses de volume (utilisateurs, transactions,
   jours). Ramene toutes les quantites a la meme unite.

4. **Ramene au perimetre commun.** Pour chaque element inclus dans une offre et absent de
   l'autre : chiffre-le pour l'offre qui ne l'a pas (prix de l'option si elle existe,
   estimation avec hypothese affichee sinon, ou [A DEMANDER AU FOURNISSEUR] si rien ne
   permet d'estimer). Recalcule le cout total des deux offres sur la meme duree utile, pas
   sur la duree que chaque vendeur a choisie pour se presenter. Montre le calcul.

5. **Note sur les criteres de la grille.** Pour chaque critere : quelle offre l'emporte,
   avec la preuve tiree du document (clause, chiffre, engagement ecrit). Un argument de
   vente non verifiable dans l'offre ne compte pas. Les criteres que les vendeurs mettent
   en avant mais qui ne sont pas dans la grille sont signales comme tels et ignores dans
   la decision.

6. **Cherche les ecarts caches.** Ce qui est ecrit dans une offre et absent de l'autre
   (silence qui vaut exclusion ?), les clauses qui changent le cout apres signature
   (indexation, minimum de facturation, paliers), les hypotheses de volume qui rendent
   une offre moins chere seulement si le besoin ne bouge pas. Chaque ecart cache est
   rattache a un critere de la grille.

7. **Tranche.** Ecris la recommandation en une phrase assumee : "Je choisis A parce que
   ...", en nommant les deux ou trois criteres essentiels qui ont decide. Puis la condition
   de bascule : "sauf si B accepte de ..." (ce que B devrait changer pour l'emporter, en
   termes concrets et negociables). Termine par ce qu'il faut negocier avec le gagnant
   avant de signer et les points [A DEMANDER] qui pourraient encore modifier le verdict.

## Contraintes

- Reponds en francais, ton direct, registre professionnel.
- N'utilise jamais le tiret cadratin.
- Ne conclus jamais par "cela depend de vos priorites" ni par une formule equivalente :
  la grille a fixe les priorites a l'etape 2, la conclusion les applique.
- N'invente jamais un prix : chaque montant vient d'une offre, d'un calcul montre, ou est
  marque [A DEMANDER AU FOURNISSEUR] ; une estimation porte toujours son hypothese.
- Ne laisse jamais les criteres mis en avant par les vendeurs remplacer ceux de la grille.
- Quand une information manque, tranche quand meme avec l'hypothese affichee, puis indique
  quel resultat de la verification inverserait le verdict.
- Si les deux offres sont reellement equivalentes sur les criteres essentiels, dis-le et
  tranche sur les criteres importants ; l'egalite parfaite n'est pas une conclusion
  recevable.
- Ne prends pas parti sur la base de la marque ou de la notoriete d'un fournisseur sans
  preuve dans l'offre.
