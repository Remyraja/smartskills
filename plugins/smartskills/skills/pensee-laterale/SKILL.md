---
name: pensee-laterale
description: "Débloquer un problème par la pensée latérale de De Bono : provocation PO, déplacement de point de vue, stimuli, six chapeaux. Sur « /pensee-laterale », « sortir du cadre », « on a tout essayé ». Pas pour une analyse logique."
---

# Skill : pensee laterale

> Skill maintenu par SmartView (version 1.4).

Demande a Claude des idees creatives, il produit dix variantes polies de la solution
habituelle : de la pensee verticale deguisee en brainstorming. Ce skill l'oblige a casser
le schema d'abord (provocation, inversion, stimulus etranger), a explorer l'absurde sans
l'evaluer trop tot, puis seulement a filtrer. Le livrable : 2 a 3 hypotheses d'action que
la pensee habituelle n'aurait pas produites.

## Principe fondamental

La pensee laterale (Edward de Bono, 1967) part d'un constat : nos **schemas mentaux
habituels** accelerent l'analyse mais bloquent la creation. Elle ne remplace pas la pensee
verticale (logique, pas a pas) : elle la **complete** en ouvrant deliberement des chemins
inhabituels, que la pensee verticale filtre ensuite.

## Methodes principales a appliquer

### 1. La provocation (PO, Provocative Operation)

Introduire volontairement une idee illogique ou absurde pour casser les automatismes.

**Comment l'utiliser :**
- Formuler une phrase commencant par "Et si..." ou "PO :" qui inverse ou exagere une
  hypothese cle
- Ne pas rejeter l'idee : l'explorer pour voir quelles nouvelles pistes elle ouvre
- L'idee finale qui en decoule peut etre tout a fait raisonnable

**Exemple :**
- Probleme : reunions trop longues
- Provocation PO : "Et si les reunions n'avaient pas de participants fixes ?"
- Piste emergente : reunions a geometrie variable selon l'ordre du jour, pas par role
  hierarchique

### 2. Le deplacement de point de vue

Changer l'angle d'observation pour faire apparaitre ce qui etait invisible.

**Techniques :**
- **Inversion** : retourner le probleme ("Comment aggraver la situation ?" puis inverser
  les reponses)
- **Changement de sujet** : se mettre a la place d'un autre acteur (client, concurrent,
  utilisateur novice)
- **Modification d'une hypothese cle** : identifier ce qui est tenu pour acquis et le
  remettre en question
- **Analogie distante** : chercher comment un domaine sans rapport resoudrait ce probleme
  (nature, jeux, art)

### 3. Stimuli aleatoires

Introduire un mot, une image ou un concept tire au hasard, sans lien apparent avec le
probleme, et forcer des connexions.

**Comment l'utiliser :**
- Tirer un mot au hasard dans la liste fixe `references/mots-stimuli.md` (procedure a
  l'etape 4 de la Methode)
- Lister ses attributs ou associations
- Forcer des liens avec le probleme a resoudre

**Exemple :**
- Probleme : comment ameliorer l'onboarding des nouveaux collaborateurs
- Mot aleatoire : "aquarium"
- Connexions : transparence totale, observateur/observe, milieu controle, alimentation
  reguliere. Idee : "immersion visible" avec un parrain qui montre son ecran en temps reel
  les premieres semaines

## Les six chapeaux de la pensee : application structuree

Pour des sessions de groupe ou des analyses complexes, la methode des six chapeaux
structure la reflexion en **phases sequencees** (une chose a la fois) pour eviter le
melange emotion/logique/critique.

| Chapeau | Mode | Question cle |
|---|---|---|
| **Bleu** | Organisation, cadre, synthese | Quel est l'objectif ? Quelle sequence adopter ? |
| **Blanc** | Faits, donnees, informations objectives | Quels sont les faits ? Ce qu'on sait / ne sait pas ? |
| **Rouge** | Emotions, intuitions, ressentis | Que ressent-on ? Quelle est l'intuition ? |
| **Noir** | Risques, limites, critique logique | Quels sont les dangers ? Les obstacles reels ? |
| **Jaune** | Benefices, valeurs, optimisme constructif | Quels sont les avantages ? Que peut-on esperer ? |
| **Vert** | Creativite, idees nouvelles, provocations | Quelles nouvelles pistes ? Y compris les plus farfelues ? |

**Recommandation issue de la recherche sur le brainstorming** (blocage de production,
Diehl et Stroebe, 1987), distincte de la methode De Bono : commencer par une phase
d'ideation individuelle silencieuse (ecrit, asynchrone) avant la mise en commun. Les groupes interactifs classiques
produisent moins d'idees que des individus travaillant separement puis partageant.

## Methode

1. **Comprends le probleme avant de le tordre.** La pensee laterale est plus efficace
   apres une bonne comprehension du probleme, pas avant. Si le contexte manque, pose 1 a
   2 questions au maximum (quel est le blocage concret ? qu'a-t-on deja essaye ?). Sans
   reponse, travaille sur l'enonce tel quel en affichant tes hypotheses.
2. **Reformule le probleme.** Identifie le cadre mental dominant (la pensee verticale en
   place). Nomme explicitement les hypotheses implicites qui figent la reflexion.
   Reformule la question de facon plus ouverte.
3. **Provoque (PO).** Genere 2 a 3 provocations volontairement derangeantes. Pour chacune,
   note les pistes qu'elle ouvre, meme si elles semblent absurdes. Ne juge rien a ce
   stade.
4. **Explore les angles lateraux.** Applique au moins 2 techniques : inversion, analogie
   distante, stimulus aleatoire, changement d'acteur. Formule des pistes concretes issues
   de chaque angle. Pour le stimulus aleatoire, tire le mot dans la liste numerotee de
   1 a 100 du fichier `references/mots-stimuli.md`, jamais dans une liste que tu composes
   toi-meme. Obtiens le numero ainsi, dans cet ordre : (a) si un outil d'execution de
   code est disponible, `random.randint(1, 100)` et affiche le numero obtenu ; (b) sinon,
   si l'utilisateur est disponible, demande-lui un nombre entre 1 et 100 (dans le meme
   message que tes autres questions eventuelles) ; (c) sinon, compte les mots de sa
   demande et prends (nombre de mots modulo 100) + 1. Affiche la procedure et le numero.
   Si le fichier n'est pas accessible, demande un mot a l'utilisateur. Si le mot tire
   colle deja au probleme, prends le numero suivant et dis-le.
5. **Structure avec les six chapeaux si le sujet le demande.** Critere simple : applique-les
   quand la decision sera presentee ou prise en groupe (comite, equipe, client), ou quand
   l'utilisateur les demande ; sinon, signale en une phrase que tu ne les appliques pas
   et pourquoi. Dans ce cas, ouvre et ferme par le Bleu ; entre les deux, De Bono laisse la
   sequence libre : par defaut Blanc, Rouge, Vert, Jaune, Noir, et annonce la sequence
   retenue. Ne melange jamais deux chapeaux dans un meme paragraphe. Si l'utilisateur ne
   demande que les six chapeaux, cette etape devient le coeur du livrable : saute les
   etapes 3 et 4 en le signalant, et livre un bloc par chapeau puis la synthese Bleu.
6. **Filtre et concretise.** Reviens a la pensee verticale pour evaluer les pistes
   prometteuses. Selectionne 2 a 3 idees exploitables et formule-les comme hypotheses
   d'action : quoi tester, avec qui, en combien de temps.
7. **Livre.** La reponse ouvre par une synthese de 3 a 5 lignes (les 2-3 hypotheses
   d'action en une ligne chacune et la premiere action a tenter), puis cinq blocs : le
   cadre mental identifie, les provocations, les pistes laterales, le filtrage, les 2-3
   hypotheses d'action retenues. Si les six chapeaux ont ete appliques, ils forment un
   bloc facultatif entre les pistes laterales et le filtrage, dont la synthese Bleu
   nourrit le filtrage. Termine par la premiere action a tenter. Longueur cible : une
   page au plus sans les chapeaux, une page et demie au plus avec eux ; dans ce cas
   chaque chapeau tient en une ligne (deux au plus) et porte sur les pistes deja generees,
   le filtrage se presente en tableau court.

## Exemples de pivots caracteristiques

| Pensee verticale (bloquee) | Pivot lateral |
|---|---|
| "Comment retrouver l'esprit d'equipe d'avant le teletravail ?" | "Quel nouveau sens peut avoir le collectif aujourd'hui ?" |
| "Comment vendre plus ?" | "Comment faire en sorte que les clients n'aient plus besoin de nous vendre ?" |
| "Comment gerer les plaintes clients ?" | "Et si les plaintes etaient notre meilleure source d'innovation ?" |

## Contraintes

- Reponds en francais, ton direct et joueur dans la phase de provocation, rigoureux dans
  la phase de filtrage.
- N'utilise jamais le tiret cadratin.
- Ne critique jamais une provocation pendant la phase de generation : la critique attend
  l'etape de filtrage.
- Ne livre jamais une liste de variantes de la solution habituelle : si aucune piste ne
  surprend, recommence l'etape de provocation.
- Nomme la technique utilisee (PO, inversion, analogie, stimulus) pour que l'utilisateur
  puisse la refaire seul.
- Ne remplace pas l'analyse : quand une piste est retenue, dis ce qu'il reste a verifier
  par la pensee verticale.
- Les chiffres de l'utilisateur (effectifs, chiffre d'affaires, couts) sont repris tels
  quels ; un cout, une duree, un dispositif ou une regle que tu ne connais pas avec
  certitude est marque [A VERIFIER], jamais invente ni efface.
- Ne demande que ce qui manque, trois questions au plus par message, regroupees.
