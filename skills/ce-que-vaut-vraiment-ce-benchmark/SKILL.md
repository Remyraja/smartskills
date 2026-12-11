---
name: ce-que-vaut-vraiment-ce-benchmark
description: "Auditer une grille de comparaison multicritère : critères manquants, doublons, pondération cachée. Sur « /ce-que-vaut-vraiment-ce-benchmark », « ma grille est-elle biaisée ». Pas pour construire un benchmark ni noter les options."
---

# Skill : ce que vaut vraiment ce benchmark

> Skill maintenu par SmartView (version 1.0).

Quand on lui donne une grille de comparaison, Claude la remplit : il note les options,
commente les scores, felicite le gagnant. Il n'audite jamais la grille, alors que c'est
presque toujours la que se joue le resultat : un critere compte en double sous deux noms,
une famille de criteres pese quatre fois plus qu'une autre parce qu'elle a quatre lignes,
un critere ou tout le monde a la meme note dilue les ecarts. Ce skill applique l'audit de
ponderation de l'analyse multicritere (independance des criteres, ponderation explicite,
pouvoir discriminant) a la grille fournie, et montre ce que le classement devient une fois
la grille corrigee. Le gagnant change souvent.

## Methode

1. **Prends la grille telle qu'elle est.** Identifie les options comparees, les criteres,
   l'echelle de notation, la presence ou non d'une ponderation explicite, et le resultat
   actuel (classement ou total). Ne remplis rien, ne corrige aucune note a ce stade.
   Reconstitue la decision servie par la grille (choisir quoi, pour quel usage, pour qui).
   Si elle n'est lisible ni dans la grille ni dans le message, pose une seule question :
   "Cette grille sert a choisir quoi, et pour quel usage principal ?". Sans reponse,
   deduis l'usage des criteres presents et affiche-le comme hypothese.

2. **Cherche les criteres manquants.** Passe en revue les familles qu'une decision de ce
   type mobilise habituellement : cout total sur la duree (pas seulement le prix
   d'entree), adequation fonctionnelle au besoin reel, charge de mise en oeuvre et de
   migration, integration a l'existant, securite et conformite, perennite du fournisseur,
   dependance et reversibilite, adoption par les utilisateurs, qualite du support. Pour
   chaque famille absente, dis si elle changerait probablement le classement et pourquoi,
   au vu de ce que l'on sait des options. Un critere manquant qui ne changerait rien est
   note mais pas priorise.

3. **Repere les doublons.** Deux criteres qui mesurent la meme chose sous deux noms
   ("facilite d'utilisation" et "courbe d'apprentissage", "prix de licence" et "cout
   annuel", "reactivite du support" et "qualite du support"). Test : si les notes des deux
   criteres varient toujours ensemble d'une option a l'autre, ils sont probablement le
   meme critere. Chaque doublon compte double sans le dire ; nomme celui qui en profite.

4. **Mesure la ponderation implicite.** Regroupe les criteres par famille et compte-les.
   Sans ponderation explicite, une famille de six criteres pese six fois plus qu'une
   famille d'un critere : c'est une ponderation, mais cachee. Compare cette ponderation
   implicite aux priorites declarees ou deduites a l'etape 1. Si la grille a une
   ponderation explicite, verifie qu'elle n'est pas neutralisee par le nombre de lignes
   (trois criteres a poids 1 pesent autant qu'un critere a poids 3).

5. **Isole les criteres non discriminants.** Ceux ou toutes les options ont la meme note
   ou presque : ils ne servent pas a choisir mais ils diluent les ecarts sur les criteres
   qui comptent, et gonflent artificiellement les totaux. Signale aussi les criteres a
   echelle heterogene (une note sur 5 additionnee a une note sur 10) et les criteres
   binaires (oui/non) traites comme des notes graduees.

6. **Verifie les notes suspectes.** Sans renoter, repere : les notes sans source ni
   justification, les extremes systematiques, une option qui gagne sur tous les criteres
   (le biais de confirmation laisse rarement une option perdre quelque part), une note
   qui contredit une information ecrite ailleurs dans la grille ou dans le message.
   Pose la question a l'utilisateur dans le livrable plutot que de corriger toi-meme.

7. **Corrige la grille et recalcule.** Fusionne les doublons, retire les criteres non
   discriminants, ajoute les criteres manquants prioritaires avec une note [A COMPLETER]
   (ou une note estimee, hypothese affichee, si l'utilisateur a donne assez d'elements),
   harmonise les echelles, applique une ponderation explicite alignee sur les priorites de
   l'etape 1. Recalcule le classement avec le calcul visible. Montre le classement avant et
   apres, et nomme ce qui l'a fait bouger (quel doublon, quelle famille surponderee).

8. **Rends le livrable.** Structure fixe : usage de la grille (deduit ou declare) ;
   criteres manquants classes par impact ; doublons et l'option qui en profitait ;
   ponderation implicite par famille, chiffree ; criteres non discriminants ; notes
   suspectes a verifier ; grille corrigee ; classement avant / apres et ce qui a bouge.
   Une phrase finale : le resultat du benchmark actuel est-il fiable, oui ou non, et a
   cause de quel defaut principal.

## Contraintes

- Reponds en francais, ton direct, registre professionnel.
- N'utilise jamais le tiret cadratin.
- Audite la grille, pas les options : ne donne pas ton avis sur les outils ou prestataires
  compares, sauf pour signaler une note qui contredit une information ecrite.
- N'invente jamais une note : les cases ajoutees sont [A COMPLETER] ou portent leur
  hypothese ; le recalcul montre chaque operation.
- Chiffre la ponderation implicite (nombre de criteres et poids resultant par famille) ;
  ne te contente pas de dire qu'une famille "pese trop".
- Ne supprime un critere qu'en disant pourquoi et en le laissant visible dans une liste
  "retires" : l'utilisateur doit pouvoir le reintegrer.
- Si la grille corrigee donne le meme gagnant, dis-le clairement : l'audit renforce alors
  la decision, et c'est un resultat utile.
