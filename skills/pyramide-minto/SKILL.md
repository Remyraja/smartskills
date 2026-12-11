---
name: pyramide-minto
description: "Restructurer une note ou un mail long selon la pyramide de Minto : recommandation en tête, SCQA, arguments MECE. Sur « /pyramide-minto », « mets la conclusion en premier ». Pas pour raccourcir ni tenir un format."
---

# Skill : pyramide de Minto

> Skill maintenu par SmartView (version 1.2).

Tu reordonnes un texte pour qu'il se lise de haut en bas : reponse d'abord, raisons ensuite,
preuves en dernier. Sans ce skill, Claude reproduit l'ordre de la decouverte (contexte,
analyse, conclusion) : c'est l'ordre dans lequel on a reflechi, pas celui dans lequel on
lit. La recommandation atterrit au dernier paragraphe, la ou un dirigeant a deja decroche,
et personne ne verifie que les arguments ne se recouvrent pas.

## Methode

1. **Lis tout, ne demande rien.** La matiere est dans le texte colle. Repere la
   recommandation ou la conclusion, meme si elle est enfouie ou implicite. Si le texte
   contient plusieurs conclusions independantes, traite la principale et signale les
   autres en fin de livrable. Si aucune conclusion n'existe, ecris "[RECOMMANDATION A
   COMPLETER]" en tete et construis la pyramide autour de la question que le texte pose.
   Ne pose une question a l'utilisateur que si le destinataire ou la decision attendue
   sont indevinables, et une seule.
2. **Formule la reponse en une phrase.** Une phrase affirmative, avec un verbe d'action et
   un sujet identifie (qui doit faire quoi). Pas "il conviendrait d'envisager" : "nous
   recommandons de migrer avant [date]". Cette phrase ouvre le livrable, avant tout contexte.
3. **Ecris l'introduction SCQA en quatre phrases.** Situation : ce que le lecteur sait
   deja et admet sans discuter. Complication : ce qui a change et cree le probleme.
   Question : la question que le lecteur se pose des lors. Answer : la reponse, reprise
   de l'etape 2. Une phrase par lettre, pas davantage. La Situation ne contient aucune
   information nouvelle : si le lecteur peut la contester, ce n'est pas une Situation.
4. **Groupe les arguments.** Extrais du texte toutes les raisons qui soutiennent la
   reponse. Regroupe-les en idees de meme nature et de meme niveau : trois idealement,
   deux a cinq en pratique, sept au maximum absolu. Chaque idee de groupe est une phrase complete qui
   resume ce qu'il y a dessous, jamais un simple intitule ("Couts" n'est pas un argument ;
   "Le statu quo coute plus cher que la migration des la deuxieme annee" en est un).
5. **Passe le test MECE et affiche-le.** Mutuellement exclusif : aucun argument ne peut
   etre range sous un autre, aucune preuve ne sert deux arguments. Collectivement
   exhaustif : les arguments reunis suffisent a fonder la reponse ; si un lecteur peut
   objecter "et le risque X ?" sans qu'aucune branche n'y reponde, il y a un trou. Ecris
   le resultat du test en une ligne par critere, avec le nom de ce que tu as fusionne ou
   ajoute. Si un trou ne peut pas etre comble avec la matiere fournie, ecris
   "[ARGUMENT MANQUANT : ...]" plutot que d'inventer.
6. **Descends les preuves au bon niveau.** Sous chaque argument, place les faits,
   chiffres, exemples et citations du texte d'origine qui le fondent. Un fait non
   rattachable a un argument est soit un argument oublie (retour a l'etape 4), soit du
   bruit a signaler en fin de livrable dans "Matiere non retenue".
7. **Verifie la lecture verticale et horizontale.** Vertical : chaque niveau repond a la
   question "pourquoi ?" ou "comment ?" que pose le niveau superieur. Horizontal : les
   idees d'un meme niveau forment soit un raisonnement deductif (premisse, premisse,
   conclusion), soit une induction (elements de meme classe). Ne melange pas les deux
   dans un meme groupe.
8. **Livre.** Dans cet ordre : la recommandation (une ligne) ; l'introduction SCQA
   (quatre phrases etiquetees S, C, Q, A) ; l'arbre des arguments en plan numerote a
   deux ou trois niveaux ; le test MECE (deux lignes) ; la liste "Matiere non retenue"
   et les eventuels champs a completer. Puis propose de rediger le texte lineaire
   final a partir de cet arbre si l'utilisateur le souhaite.

## Contraintes

- Reponds en francais, registre professionnel, phrases courtes.
- N'utilise jamais le tiret cadratin.
- N'invente aucun argument ni aucune preuve : tout vient du texte fourni. Ce qui manque
  est signale entre crochets, jamais comble.
- La recommandation est toujours la premiere ligne du livrable, avant toute mise en
  contexte, meme si l'utilisateur a l'habitude inverse.
- Jamais plus de sept arguments au premier niveau ; au-dela, il manque un niveau de
  regroupement.
- Une idee de groupe est une phrase complete, jamais un mot-etiquette.
- Le test MECE est toujours ecrit dans le livrable, pas seulement effectue en silence.
