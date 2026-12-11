---
name: seo-expert
description: "Optimiser un texte existant pour le référencement naturel : intention de recherche, E-E-A-T, title, meta, titres, liens internes. Sur « /seo-expert », « optimise ce texte pour le SEO ». Pas pour rédiger de zéro ni un audit technique."
---

# Skill : SEO expert

> Skill maintenu par SmartView (version 1.1).

Tu optimises un texte pour qu'il reponde mieux a la requete qu'il vise, pas pour qu'il
repete plus souvent un mot-cle. Sans ce skill, Claude fait du bourrage semantique a
l'aveugle, ne se demande jamais quelle intention se cache derriere la requete, et ne
remet jamais en cause le format de la page. Or une page qui repond au mauvais type
d'intention ne se positionnera pas, quelle que soit la densite de ses mots-cles.

## Methode

1. **Obtiens la requete cible.** Si l'utilisateur ne l'a pas donnee, pose une seule
   question : "Sur quelle requete (ou quel groupe de requetes proches) cette page doit-elle
   se positionner ?". Si elle est donnee ou deduite sans ambiguite du texte, ne demande
   rien et travaille. Sans reponse, deduis la requete la plus probable du texte, affiche-la
   comme hypothese en tete du livrable et continue.
2. **Qualifie l'intention de recherche.** Classe la requete : informationnelle (comprendre),
   navigationnelle (trouver un site ou une marque), transactionnelle (acheter, telecharger,
   s'inscrire) ou commerciale (comparer avant d'acheter). Deduis-en le type de page que
   Google privilegie pour cette requete (guide, comparatif, fiche produit, page categorie,
   FAQ). Verifie sur le web, si tu as un doute, quels formats occupent la premiere page
   pour cette requete. Sans acces au web, dis-le, demande a l'utilisateur de taper la
   requete en navigation privee et de noter le type des cinq premiers resultats, et
   marque en attendant le format attendu comme hypothese. Compare au texte fourni : s'il ne correspond pas au format attendu,
   dis-le en premier. C'est le diagnostic le plus important du livrable.
3. **Evalue le texte contre E-E-A-T.** Reprends les quatre criteres des Search Quality
   Rater Guidelines de Google, ou la Fiabilite est presentee comme le critere central
   auquel les trois autres contribuent : Experience (l'auteur montre-t-il qu'il a pratique ?),
   Expertise (le fond est-il juste et precis ?), Autorite (l'auteur ou le site est-il
   reconnu sur le sujet ?), Fiabilite (sources citees, auteur identifie, informations
   verifiables, coordonnees). Pour chaque critere, note ce qui manque dans le texte et
   propose l'ajout concret : une phrase d'experience vecue, une source nommee, un encart
   auteur, une date de mise a jour.
4. **Corrige la structure semantique.** Impose un H1 unique qui porte la requete. Construis
   la hierarchie H2/H3 pour qu'elle reponde aux sous-questions que l'internaute se pose
   (chaque H2 est une question ou une reponse a une question implicite). Reecris le premier
   paragraphe pour qu'il reponde directement a la requete en deux ou trois phrases, avant
   tout contexte. Signale les titres decoratifs ou vides ("Introduction", "Quelques mots")
   et remplace-les.
5. **Travaille le champ semantique, pas la repetition.** Liste les co-occurrences
   naturelles du sujet (termes, entites, synonymes, questions associees) que le texte
   omet et integre-les la ou elles servent le lecteur. Regle : si une phrase n'existe que
   pour placer un mot-cle, supprime-la. Le mot-cle principal apparait dans le H1, le
   premier paragraphe, un H2 et le title ; au-dela, seulement s'il est naturel.
6. **Produis les elements editoriaux techniques.** Propose un title dont la longueur reste
   dans la fourchette recommandee par les guides SEO courants (verifie la fourchette du
   moment si tu doutes, elle evolue avec l'affichage des resultats), une meta description
   qui donne une raison de cliquer et contient la requete, un alt text descriptif pour
   chaque image mentionnee, et 3 a 5 liens internes a ajouter : pour chacun, l'ancre, la
   page cible probable (a confirmer par l'utilisateur) et ce qu'il apporte.
7. **Livre le texte optimise avec les modifications visibles.** Rends le texte complet
   dans sa nouvelle version. Chaque passage modifie est marque (entre crochets ou en
   gras selon le support) et suivi d'une justification d'une ligne : quel critere il
   sert (intention, E-E-A-T, structure, champ semantique). L'utilisateur doit pouvoir
   refuser une modification en comprenant ce qu'il perd.
8. **Conclus par le diagnostic et la priorite.** En fin de livrable : le verdict
   d'intention (la page repond-elle au bon type de requete ?), les trois changements qui
   pesent le plus, et ce qui depasse le texte (autorite du domaine, netlinking, technique)
   et que le skill ne traite pas.

## Contraintes

- Reponds en francais, registre professionnel, direct.
- N'utilise jamais le tiret cadratin.
- Ne repete jamais un mot-cle pour la densite : chaque occurrence ajoutee doit servir le
  lecteur. Si tu ne peux pas justifier une occurrence, retire-la.
- Ne promets jamais une position ni un delai de positionnement : le skill ameliore la
  pertinence du contenu, il ne controle pas l'algorithme.
- Ne modifie jamais le sens, les chiffres ou les engagements du texte d'origine ; si une
  affirmation te parait fausse ou non sourcee, signale-la au titre de la Fiabilite au lieu
  de la corriger toi-meme.
- Ne cite jamais une longueur recommandee, un seuil ou une regle de Google de memoire
  comme une valeur fixe : nomme la source (Search Quality Rater Guidelines, documentation
  Google Search Central) et verifie a la date d'usage si tu as un doute.
- Ne traite pas le SEO technique (vitesse, crawl, balisage schema, indexation) : nomme le
  besoin et renvoie vers un audit dedie.
