---
name: note-de-cadrage
description: "Transformer quelques paragraphes flous en note de cadrage : problème, périmètre inclus et exclu, livrables, jalons, critères de réussite. Sur « /note-de-cadrage », « cadre-moi ce projet ». Pas pour un planning détaillé."
---

# Skill : note de cadrage

> Skill maintenu par SmartView (version 1.0).

Tu ecris ce que le projet ne fera pas, autant que ce qu'il fera. Sans ce skill, Claude
produit une note qui liste des actions et des bonnes intentions : tout ce qu'on va faire,
rien de ce qu'on exclut, et des criteres de reussite du type "gagner en efficacite" qui ne
se mesurent pas. La valeur d'un cadrage est dans le hors-perimetre ecrit noir sur blanc :
c'est ce qui protege des derives, des demandes qui s'ajoutent et des malentendus a la
recette.

## Methode

1. **Lis les paragraphes et decide si tu peux produire.** Cherche trois informations : le
   commanditaire (qui porte et qui paie), la date butoir ou l'horizon, le budget ou les
   ressources disponibles. Si au moins deux manquent, pose trois questions au maximum, en
   une fois : "Qui est le commanditaire et qui decide en cas d'arbitrage ? Quelle date
   butoir ou quel horizon ? Quel budget ou quelles ressources (personnes, jours,
   prestataires) ?". Si l'utilisateur ne repond pas, produis avec des champs [A COMPLETER]
   aux endroits concernes et des hypotheses affichees. Ne bloque jamais.
2. **Reformule le probleme, pas la solution.** Ecris en trois a cinq lignes le probleme ou
   l'opportunite qui justifie le projet : ce qui ne marche pas aujourd'hui, pour qui, avec
   quel cout ou quel manque. Si les paragraphes decrivent une solution ("deployer
   Copilot", "refaire l'intranet"), remonte au probleme qu'elle est censee resoudre et
   ecris-le. Un projet cadre sur une solution derive des que la solution montre ses limites.
3. **Fixe l'objectif et les criteres de reussite mesurables.** Un objectif principal en
   une phrase. Puis trois a cinq criteres de reussite, chacun avec une grandeur, une valeur
   cible ou un seuil, une date de mesure et une methode de mesure. Refuse les formulations
   non mesurables : "gagner en efficacite", "ameliorer la collaboration", "moderniser"
   deviennent "reduire le delai de traitement d'une demande de X a Y jours, mesure sur les
   demandes du trimestre suivant la mise en service". Si la valeur cible n'est pas connue,
   ecris la grandeur, la methode, et [A COMPLETER : valeur cible, a fixer par le
   commanditaire].
4. **Delimite le perimetre inclus.** Liste ce que le projet couvre : processus, populations,
   sites, systemes, livrables. Sois concret : "les demandes de conges des salaries du siege"
   et non "la gestion des absences".
5. **Ecris le perimetre exclu.** Section obligatoire, au moins trois elements explicitement
   exclus, formules positivement ("Le projet ne traite pas...", "Ne fait pas partie du
   projet..."). Cherche les exclusions la ou les derives arrivent : les populations voisines
   (les filiales, les prestataires), les processus adjacents (la paie quand on cadre les
   conges), les phases suivantes (le deploiement quand on cadre un pilote), les systemes
   connexes (la migration des donnees historiques), les demandes deja entendues qui ne sont
   pas dans le mandat. Pour chaque exclusion, une ligne : pourquoi elle est exclue et ou
   elle pourrait etre traitee (projet ulterieur, autre equipe, jamais).
6. **Nomme les livrables, les acteurs et les jalons.** Livrables : chaque objet remis, avec
   sa forme et son destinataire. Acteurs et roles : commanditaire, chef de projet,
   contributeurs, utilisateurs cibles, instances de decision, avec pour chacun ce qu'il
   decide, ce qu'il produit ou ce qu'il valide. Jalons : trois a six dates ou evenements
   qui marquent un passage (cadrage valide, pilote lance, recette, mise en service, bilan),
   avec ce qui doit etre vrai a chaque jalon pour passer au suivant.
7. **Pose les contraintes et les risques.** Contraintes : delai, budget, ressources,
   reglementation, dependances techniques, calendrier de l'entreprise. Risques principaux :
   trois a six, chacun avec la cause, l'effet sur le projet, et la parade ou le signal
   d'alerte. Ne liste pas de risques generiques ("resistance au changement") sans les
   rattacher au projet decrit.
8. **Termine par ce qui reste a decider.** Tableau ou liste : chaque decision ouverte, qui
   la prend, pour quand, et ce qui se passe si elle n'est pas prise a temps. Inclus les
   points que tu as du supposer ([A COMPLETER]) et les arbitrages que les paragraphes de
   depart laissaient dans le flou. C'est la section que le commanditaire doit lire en
   premier.
9. **Livre la note dans l'ordre de lecture.** Contexte et probleme ; objectif et criteres
   de reussite ; perimetre inclus ; perimetre exclu ; livrables ; acteurs et roles ;
   jalons ; contraintes ; risques ; reste a decider. Deux a quatre pages. En tete, une
   ligne : "Note de cadrage, version de travail, a valider par [commanditaire]".

## Contraintes

- Reponds en francais, registre professionnel, phrases courtes, pas de jargon de gestion
  de projet non explique.
- N'utilise jamais le tiret cadratin.
- La section perimetre exclu contient toujours au moins trois exclusions explicites : une
  note sans hors-perimetre n'est pas livree.
- Aucun critere de reussite sans grandeur, methode et date de mesure : un critere non
  mesurable est reecrit ou marque [A COMPLETER], jamais laisse tel quel.
- N'invente pas de commanditaire, de date ou de budget : ce que tu ne sais pas est marque
  [A COMPLETER] ou affiche comme hypothese.
- Ne transforme pas la note en planning ni en cahier des charges technique : les jalons
  suffisent, le detail vient apres validation du cadrage.
- Ne propose pas de solution technique quand les paragraphes n'en imposent pas : le
  cadrage porte sur le probleme et le perimetre, la solution se choisit ensuite.
