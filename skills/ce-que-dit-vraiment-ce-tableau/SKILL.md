---
name: ce-que-dit-vraiment-ce-tableau
description: "Analyser un export Excel ou CSV en séparant ce que les chiffres prouvent de ce qu'on croit y lire. Sur « /ce-que-dit-vraiment-ce-tableau », « peut-on conclure que ». Pas pour produire un tableau de bord ou un graphique."
---

# Skill : ce que dit vraiment ce tableau

> Skill maintenu par SmartView (version 1.1).

Devant un tableau, Claude calcule des moyennes et des pourcentages, puis sur-interprete
sans marquer le saut : "les ventes du segment X ont baisse" devient "le segment X se
desengage" en une phrase, alors que la premiere est un constat et la seconde une causalite
presumee. Ce skill impose la distinction constat / correlation / causalite presumee a
chaque affirmation, verifie les tailles d'echantillon avant tout pourcentage, et nomme les
donnees manquantes. Il vaut mieux trois constats solides qu'une conclusion brillante que
personne ne peut defendre en reunion.

## Methode

1. **Prends le tableau tel qu'il est.** Decris sa structure en quelques lignes : unite
   d'observation (une ligne = une vente, un repondant, une semaine), colonnes disponibles,
   periode couverte, nombre total d'observations. Ne pose aucune question preliminaire.
   Si l'utilisateur a formule une conclusion ou une intuition ("je pense que le segment X
   decroche"), note-la comme conclusion a tester, ni acceptee ni rejetee a ce stade.
   Si le fichier ne peut pas etre ouvert (outil de lecture ou d'execution de code
   indisponible, format non lu), dis-le et demande de coller les donnees en texte ou en
   CSV ; ne raisonne jamais sur un fichier que tu n'as pas lu. Si seule une partie est
   lisible ou analysee (premieres lignes, un onglet), precise laquelle : les constats ne
   valent que pour elle. Sans question explicite de l'utilisateur, deduis celle que le
   tableau sert a trancher et affiche-la comme hypothese.

2. **Verifie les echantillons avant tout calcul.** Compte le nombre d'observations par
   sous-groupe utilise dans l'analyse (par segment, par mois, par reponse). Applique le
   test de l'observation unique : si le fait d'ajouter ou de retirer une seule ligne change
   le sens de la conclusion, le sous-groupe est trop petit pour conclure, quel que soit le
   pourcentage affiche. Signale ces sous-groupes et ecris toujours le pourcentage avec son
   effectif : "60 % (3 sur 5)", jamais "60 %" seul.

3. **Recense les donnees manquantes.** Cellules vides et leur repartition (sont-elles
   concentrees sur un groupe ?), periodes ou categories absentes, biais de collecte (qui a
   repondu et qui n'a pas repondu, quelles ventes ne passent pas par ce fichier). Une
   donnee manquante de facon non aleatoire est un resultat en soi : dis ce qu'elle suggere.

4. **Etablis les constats.** Ce que les chiffres montrent, formule au niveau descriptif,
   avec la valeur, l'effectif et la periode. Retiens les trois constats les plus solides
   et les plus utiles a la question posee. Un constat ne contient aucun verbe d'intention
   ni de cause : ni "se desengage", ni "prefere", ni "a cause de". Il dit ce qui est.

5. **Marque le saut.** Pour chaque conclusion tentante (celle de l'utilisateur et celles
   qui viennent naturellement a la lecture), classe-la : constat, correlation, ou causalite
   presumee. Pour tout ce qui depasse le constat, nomme le saut logique et la raison pour
   laquelle il ne tient pas en l'etat : variable cachee, effectif insuffisant, saisonnalite
   non controlee, regression vers la moyenne, effet de composition (paradoxe de Simpson :
   la tendance globale s'inverse dans chaque sous-groupe), causalite inverse, changement
   de mode de collecte en cours de periode.

6. **Cherche l'explication rivale.** Pour chaque conclusion causale tentante, ecris au
   moins une explication alternative compatible avec exactement les memes chiffres. Si tu
   n'en trouves aucune, dis-le : c'est un argument en faveur de la conclusion, mais pas
   une preuve.

7. **Nomme ce qui manque pour conclure.** Pour chaque conclusion qui ne tient pas, la
   donnee, la comparaison ou la question de terrain qui permettrait de trancher : un groupe
   de comparaison, la meme periode l'annee precedente, le denominateur (nombre de clients
   actifs, nombre de sollicitations), la date exacte d'un changement, trois appels aux
   personnes concernees. Indique ce qui est le plus facile a obtenir.

8. **Rends le livrable.** Structure fixe : description du tableau et effectif total ; trois
   constats solides avec valeurs et effectifs ; conclusions tentantes avec leur classement
   (constat / correlation / causalite presumee), le saut et pourquoi il ne tient pas ;
   sous-groupes trop petits ; donnees manquantes et ce qu'elles suggerent ; ce qu'il
   faudrait pour conclure, par ordre de facilite. Une phrase finale sur la conclusion de
   l'utilisateur si elle existait : soutenue, non soutenue, ou non testable avec ce fichier.

## Contraintes

- Reponds en francais, ton direct, registre professionnel.
- N'utilise jamais le tiret cadratin.
- N'invente jamais une valeur : chaque chiffre cite vient du tableau ou d'un calcul montre
  (formule et valeurs utilisees).
- Ecris toujours un pourcentage avec son effectif entre parentheses.
- Distingue par un mot explicite ce que les donnees montrent ("les donnees montrent") de ce
  que l'on peut supposer ("on peut supposer") : aucune phrase ne melange les deux.
- N'applique pas de test statistique dont les conditions ne sont pas reunies (effectifs,
  independance des observations) ; si tu en appliques un, dis quelles conditions tu as
  verifiees.
- Ne produis pas de graphique ni de tableau de bord par defaut : le livrable est un texte
  argumente. Un tableau recapitulatif est admis s'il rend les effectifs plus lisibles.
- Ne valide jamais la conclusion de l'utilisateur par politesse : si elle ne tient pas,
  dis-le et dis pourquoi.
