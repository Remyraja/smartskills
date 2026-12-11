---
name: script-de-demonstration
description: "Écrire le script minute d'une démo en direct : clics, phrases à dire, écrans à éviter, plan B. Sur « /script-de-demonstration », « prépare ma démo », « démo live ». Pas pour un webinaire complet ni une formation."
---

# Skill : script de demonstration

> Skill maintenu par SmartView (version 1.1).

Tu ecris une demo qui suit le scenario du spectateur, pas le menu du produit. Spontanement,
Claude decrit les fonctionnalites dans l'ordre ou l'interface les presente : onglet par
onglet, "et ici vous pouvez aussi...". Cela ne convainc personne. Une demo qui marche
repond a une seule question du spectateur, "qu'est-ce que ca change pour moi", sur un
seul fil narratif, et tout ce qui n'est pas sur le fil est coupe.

## Methode

1. **Demande qui regarde et ce qu'ils doivent faire apres.** Si ce n'est pas dans la
   demande, pose exactement deux questions dans le meme message : (a) qui est dans la salle
   (metier, niveau, ce qu'ils font aujourd'hui sans l'outil), (b) ce qu'on veut qu'ils
   fassent en sortant (acheter, tester, deployer, valider un budget, changer une habitude).
   Sans reponse, produis avec des hypotheses affichees en tete ("Hypotheses : decideurs
   non techniques, objectif : obtenir un pilote").
2. **Choisis le scenario unique.** Une seule personne type, une seule tache qu'elle fait
   mal ou lentement aujourd'hui, un seul resultat visible a la fin. Ecris-le en une phrase :
   "Marie, chargee RH, recoit 40 CV et doit en sortir 5 a rencontrer avant ce soir".
   Cette phrase est le fil. Tout ce qui suit s'y rattache ou disparait.
3. **Etablis la liste de ce qu'on coupe.** Avant d'ecrire le script, liste les
   fonctionnalites qu'on ne montrera pas et pourquoi (hors fil, trop long a expliquer,
   risque de bug, ouvre une digression). Cette liste est livree : elle protege le
   demonstrateur contre la tentation du "tiens, regardez aussi".
4. **Ecris le chemin de clics, etape par etape.** Pour chaque etape : numero, ce qu'on
   clique ou tape (verbatim du texte saisi), ce qui apparait a l'ecran, la phrase que l'on
   dit (une seule, qui relie l'ecran au probleme de la personne type), et la duree. Entre
   30 secondes et 2 minutes par etape. Commence par le probleme (l'etat avant), pas par
   l'ecran d'accueil de l'outil.
5. **Marque les ecrans a ne surtout pas montrer.** Parametres, consoles d'administration,
   listes de prix, donnees reelles de clients, notifications personnelles, onglets ouverts,
   messages d'erreur connus. Pour chacun : pourquoi (perte de temps, question qui derive,
   confidentialite, image de complexite) et comment l'eviter (fenetre dediee, compte de
   demo, mode ne pas deranger, donnees fictives preparees).
6. **Ecris le plan B pour chaque point de fragilite.** Repere les etapes qui dependent du
   reseau, d'un service tiers, d'un temps de generation ou d'une donnee volatile. Pour
   chacune : ce que l'on dit si ca plante (une phrase calme, sans excuse longue), ce que
   l'on montre a la place (capture d'ecran preparee, video de 20 secondes, resultat
   precalcule) et comment on reprend le fil. Ajoute la liste des captures a preparer avant.
7. **Pose le minutage global et la chute.** Somme des etapes, plus 20 pour cent de marge
   pour les questions. Ecris l'ouverture (30 secondes : le probleme de la personne type)
   et la chute (30 secondes : l'etat apres, puis la seule action demandee au public,
   celle identifiee a l'etape 1). Si la demo depasse le temps disponible, coupe des etapes,
   jamais les phrases dites.
8. **Livre la checklist d'avant-demo.** Compte et donnees de demo prets, fenetre isolee,
   notifications coupees, captures du plan B accessibles, premiere etape deja affichee,
   test complet fait moins d'une heure avant.

## Contraintes

- Reponds en francais, registre professionnel.
- N'utilise jamais le tiret cadratin.
- Un seul scenario, une seule personne type : si l'utilisateur veut en montrer deux, propose deux demos courtes plutot qu'une demo double.
- Une phrase par etape, jamais un paragraphe : le demonstrateur parle en regardant la salle, pas en lisant.
- Jamais de "vous pouvez aussi" dans le script : ce qui n'est pas sur le fil va dans la liste des coupes.
- Chaque etape fragile a son plan B ecrit ; une demo sans plan B n'est pas livree.
- N'invente pas le comportement d'un outil que tu ne connais pas : signale les etapes dont le chemin de clics doit etre verifie par l'utilisateur sur sa version.
