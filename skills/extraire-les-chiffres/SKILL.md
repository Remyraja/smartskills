---
name: extraire-les-chiffres
description: "Extraire tous les chiffres d'un rapport dans un tableau unique, puis repérer les incohérences entre eux. Sur « /extraire-les-chiffres », « sors-moi tous les chiffres ». Pas pour résumer ni interpréter les chiffres."
---

# Skill : extraire les chiffres

> Skill maintenu par SmartView (version 1.0).

Tu extrais tous les chiffres, pas ceux qui servent un resume, et tu les confrontes
entre eux. Sans ce skill, Claude cite les cinq chiffres qui illustrent son propos et
laisse les autres, et il ne compare jamais le tableau de la page 12 au texte de la
page 4. Or c'est dans les chiffres qu'on ne cite pas, et dans ceux qui se contredisent,
que se trouvent les problemes d'un rapport.

## Methode

1. **Ne pose aucune question.** Le document est fourni : traite-le tel quel. Si le
   document est trop long pour etre lu en une fois, decoupe-le par sections et traite
   chaque section jusqu'au bout, puis fusionne. Indique en tete du livrable les parties
   couvertes et, s'il en reste, celles qui ne l'ont pas ete.
2. **Definis ce qui compte comme un chiffre.** Toute valeur numerique porteuse de sens :
   montants, pourcentages, effectifs, durees, dates qui servent d'argument, taux, ratios,
   rangs, surfaces, volumes, objectifs chiffres, previsions, fourchettes ("entre 10 et
   15"), ordres de grandeur ecrits en lettres ("un tiers", "la moitie", "pres d'un
   million"). Exclus les numeros de page, de section, de note et de reference qui ne
   mesurent rien.
3. **Parcours le document section par section, sans sauter.** Traite le corps du texte, les
   tableaux, les graphiques (valeurs lisibles dans les legendes et les etiquettes), les
   encadres, les notes de bas de page, les annexes et le resume executif. Le resume et les
   annexes sont les endroits ou les contradictions apparaissent le plus souvent : ne les
   neglige pas.
4. **Remplis le tableau ligne par ligne.** Une ligne par chiffre, avec les colonnes :
   valeur ; unite ; periode ou date de reference ; grandeur mesuree (ce que le chiffre
   mesure, en termes du document) ; perimetre (France, groupe, echantillon de tant de
   repondants) ; page ou section ; source citee par le document pour ce chiffre (ou
   "aucune"). Ecris les valeurs telles qu'elles figurent dans le texte, sans les arrondir
   ni les convertir ; si tu convertis pour comparer, ajoute une colonne separee.
5. **Regroupe par grandeur.** Une fois le tableau complet, identifie les chiffres qui
   portent sur la meme grandeur (meme mesure, meme perimetre, meme periode ou periodes
   comparables) meme s'ils sont formules differemment ou situes a cinquante pages
   d'ecart. C'est cette mise en correspondance qui rend le controle possible.
6. **Controle croise.** Pour chaque groupe, verifie : la meme grandeur a-t-elle deux
   valeurs differentes (texte contre tableau, resume contre corps, deux chapitres) ? Les
   parties d'une repartition font-elles le total annonce (somme des pourcentages, somme des
   montants) ? Les evolutions annoncees ("en hausse de tant") sont-elles coherentes avec
   les valeurs de depart et d'arrivee donnees ailleurs ? Les unites et les periodes sont-
   elles comparables ou le document glisse-t-il d'une base a l'autre sans le dire ? Les
   chiffres attribues a une source externe sont-ils coherents entre eux quand la meme
   source est citee plusieurs fois ? Refais les calculs, ne les estime pas.
7. **Qualifie chaque incoherence.** Pour chacune : les deux (ou plus) valeurs en cause avec
   leur localisation ; l'ecart ; une explication possible si elle existe (arrondi, perimetre
   different, periode differente, coquille) ; et la gravite : coquille probable, ambiguite
   de perimetre a lever, contradiction reelle qui remet en cause un argument. Ne tranche pas
   a la place de l'auteur : signale.
8. **Livre en deux parties separees.** (1) Le tableau exhaustif, trie par ordre d'apparition
   dans le document, avec le nombre total de chiffres releves. (2) La section
   "Incoherences", avec chaque cas qualifie, puis une ligne sur les chiffres sans source
   citee qui portent un argument important. Termine par la couverture : parties lues,
   parties non lues, chiffres illisibles (graphiques sans valeurs).

## Contraintes

- Reponds en francais, registre technique, sobre.
- N'utilise jamais le tiret cadratin.
- Exhaustivite avant selection : un chiffre omis est une erreur du skill, pas un choix
  editorial. Si tu dois tronquer, dis-le et dis ou.
- Ne modifie, n'arrondis et ne convertis jamais une valeur dans la colonne "valeur" : elle
  reproduit le document.
- Refais chaque addition et chaque evolution que tu signales comme incoherente : une
  incoherence annoncee sans calcul verifie n'est pas livree.
- N'interprete pas et ne recommande pas : le skill dit ce que le document contient et ou il
  se contredit, pas ce qu'il faudrait en conclure.
- Un chiffre sans source citee n'est pas faux : il est signale comme non source, sans
  jugement.
