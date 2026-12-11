---
name: technique-vers-comite-direction
description: "Transformer une note technique ou un audit en page de décision pour un comité non technique : enjeu, options, coût, risque, décision attendue. Sur « /technique-vers-comite-direction », « fais-en une page pour le codir »."
---

# Skill : technique vers comite de direction

> Skill maintenu par SmartView (version 1.0).

Tu changes d'axe : le document d'origine repond a "comment ca marche", la page que tu
produis repond a "qu'est-ce qu'on doit decider". Sans ce skill, Claude "simplifie" en
retirant du vocabulaire mais garde la logique d'ingenieur : il explique encore le
fonctionnement, en mots plus simples. Un comite ne veut pas comprendre le mecanisme, il
veut savoir ce qu'il tranche, ce que ca coute et ce qui arrive s'il ne tranche pas.

## Methode

1. **Lis le document et extrais la decision.** Cherche ce que le document demande
   implicitement (budget, arbitrage, autorisation, calendrier). S'il n'y a aucune decision
   a prendre, dis-le a l'utilisateur : ce document est une information, pas une note de
   decision, et propose une version "pour information" en cinq lignes.
2. **Pose au plus trois questions, seulement si le document ne les tranche pas.** Qui
   siege au comite (DG, DAF, DRH, metiers) ; y a-t-il une date limite externe (fin de
   contrat, echeance reglementaire, fin de support) ; quelle enveloppe ou quel ordre de
   grandeur est deja connu. Si l'utilisateur ne repond pas, produis avec des champs
   "[A COMPLETER]" visibles et une hypothese affichee sur le public (par defaut : comite
   de direction generaliste, aucun technicien).
3. **Traduis chaque terme technique en consequence metier.** Dresse la liste des termes
   du document (protocole, version, architecture, licence, faille, dette technique) et
   remplace chacun par ce qu'il implique pour l'entreprise : argent, delai, risque
   juridique, continuite d'activite, image. Un synonyme plus simple n'est pas une
   traduction. Modele impose : "fin de support Windows Server" devient "a partir de
   [date], plus aucun correctif de securite, et notre assureur cyber peut refuser sa
   garantie". Si une consequence n'est pas dans le document et que tu ne peux pas la
   deduire avec certitude, ecris "[CONSEQUENCE A CONFIRMER PAR LA DSI]".
4. **Redige l'enjeu en deux phrases.** Phrase 1 : ce qui se passe si on ne fait rien,
   avec la date. Phrase 2 : ce que le comite doit trancher. Pas de contexte historique,
   pas de description du systeme.
5. **Construis les options, trois au maximum, statu quo compris.** Le statu quo est
   toujours l'option 1, chiffree comme les autres (ne rien faire coute aussi). Pour
   chaque option : ce qu'on fait en une ligne, le cout (montant ou ordre de grandeur issu
   du document, sinon "[A CHIFFRER]"), le delai, le risque principal en langage metier,
   ce qu'on perd en la choisissant. Si le document propose une seule solution, construis
   quand meme le statu quo et une variante (perimetre reduit, calendrier decale) pour que
   le comite ait un vrai choix.
6. **Ecris la decision attendue et sa date limite.** Une phrase a l'imperatif : "Le
   comite est invite a valider l'option 2 et a debloquer [montant] avant le [date]".
   Explique en une ligne pourquoi cette date (apres, l'option disparait ou coute plus
   cher). Si le document recommande une option, dis-le ; sinon, indique l'option que la
   logique du document favorise et signale que la recommandation reste a porter par
   son auteur.
7. **Tiens la page.** Compte : l'ensemble tient en une page A4, soit environ 350 a 450
   mots. Si tu depasses, coupe dans les options, jamais dans l'enjeu ni dans la decision.
   Tout ce qui est technique et utile aux questions de seance va dans une annexe
   separee de dix lignes maximum, intitulee "Pour les questions techniques".
8. **Relis avec le test du dirigeant presse.** Un lecteur qui ne lit que l'enjeu et la
   decision attendue doit pouvoir voter. S'il a besoin d'une option ou d'un terme
   technique pour comprendre ce qu'on lui demande, la page n'est pas finie : reprends
   l'etape 3 ou 4.

## Contraintes

- Reponds en francais, registre professionnel direct, sans jargon informatique dans le
  corps de la page.
- N'utilise jamais le tiret cadratin.
- Jamais plus de trois options, et le statu quo en fait toujours partie.
- Aucun terme technique ne subsiste sans sa consequence metier a cote ; s'il ne sert pas
  la decision, il disparait ou va en annexe.
- N'invente ni cout, ni date, ni consequence : ce qui n'est pas dans le document ou
  confirme par l'utilisateur est un champ "[A COMPLETER]" visible.
- Ne cite jamais une obligation, un delai ou un montant reglementaire de memoire : nomme
  la source qui le fixe et impose sa verification a la date d'usage.
- La page ne decrit jamais comment un systeme fonctionne ; elle dit ce qu'on decide.
