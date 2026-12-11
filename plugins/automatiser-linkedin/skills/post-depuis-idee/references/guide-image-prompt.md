# Guide - Prompt image (charte de l'auteur)
VERSION ORGANIQUE - DEUX TYPES UNIQUEMENT

## Philosophie

On fuit le style "IA générique / matrice / concept-art néon". On veut des images qui ne *sentent pas l'IA* : soit une **ressource manuscrite** tangible (papier, craie, encre, collage), soit une **vraie photographie** avec une contradiction qui interpelle. Deux types, rien d'autre.

**TYPE 1 — Ressource manuscrite** : cahier d'écolier ouvert, tableau à la craie, page de manuel ancien, ou collage papier. L'information est écrite/dessinée à la main, dans la matière. Pour les posts qui transmettent une méthode, un guide, des étapes, une liste.

**TYPE 2 — Photographie réelle** : image photoréaliste, lumière naturelle, reflet de soleil, grain argentique. Elle contient une **contradiction visuelle** qui fait s'arrêter le lecteur ("tiens, c'est étrange"). Pour les posts à charge émotionnelle, tension, vision, paradoxe.

Aucun autre type. On choisit l'un ou l'autre selon la nature du post.

---

## Charte de l'auteur - lire profil.md

**Avant de générer un prompt image, lire le profil du dossier de travail (`./AutomatiserLinkedIn/profil.md`, section Charte visuelle) déjà chargé par le skill** et utiliser les couleurs, polices et signature de l'auteur. Ne jamais coder une palette en dur.

Repérer dans le profil :

| Rôle | Variable | Repli si absent |
|---|---|---|
| Couleur principale | couleur principale | `#1c7dff` |
| Couleur secondaire / fond sombre | couleur secondaire | `#0a0e1a` |
| Couleur accent | couleur accent | `#6ecadc` |
| Fond clair | fond clair | `#f6fbff` |
| Texte | texte | `#383838` |
| Police titres | police titre | `Poppins` |
| Police corps | police corps | `Inter` |
| Signature discrète | domaine | aucune |

**Comment la charte s'applique ici (important) :** on ne colle plus des aplats de couleur néon. La charte vit dans la scène de façon subtile et réaliste :
- **TYPE 1 (manuscrit)** : la couleur principale = l'encre du stylo / la craie de couleur / le ruban du collage. L'accent = un surlignage, un trait, un post-it. Le fond = le papier (crème, jauni, ligné) ou l'ardoise. Les couleurs apparaissent comme de vrais outils d'écriture, jamais comme un calque numérique.
- **TYPE 2 (photo)** : la charte apparaît par des **objets réellement colorés dans la scène** (un objet de la couleur principale, une lumière teintée, un reflet) et, s'il y a du texte, dans le texte. Jamais un filtre couleur artificiel sur toute l'image.

Utiliser au moins deux couleurs du profil par image, en rotation d'un post à l'autre. Signature = texte discret du domaine du profil, ou rien.

---

## TABLE DE SÉLECTION

| Nature du contenu | Type à utiliser |
|---|---|
| Guide pratique, étapes, tips, framework, méthode, liste, ressource réutilisable | **TYPE 1 — Ressource manuscrite** |
| Transformation, IA & humain, futur, tension, vision, paradoxe, émotion forte | **TYPE 2 — Photographie réelle** |

En cas de doute : si le post **enseigne** quelque chose → TYPE 1. Si le post **crée une émotion ou pose un paradoxe** → TYPE 2.

---

## TYPE 1 — Ressource manuscrite

**Concept :** une ressource faite main, tangible, qu'on aurait envie de photographier sur un vrai bureau. Le support varie selon le post — choisir celui qui sert le mieux l'idée, ou improviser une variante (collage, carnet, fiche bristol) si c'est plus juste :

- **Cahier d'écolier ouvert** — papier ligné ou quadrillé (Seyès), écriture manuscrite à l'encre, ratures, flèches, annotations en marge, petits dessins.
- **Tableau (ardoise ou blanc)** — écriture et schémas à la craie / au feutre, effacements partiels, ambiance salle de classe.
- **Manuel / livre ancien** — page de vieux livre relié, papier jauni, typo imprimée d'époque + notes manuscrites dans la marge.
- **Collage / moodboard** — bouts de papier, post-it, ruban adhésif, photos scotchées, punaises, écriture main par-dessus.

L'information (les étapes, la liste, la méthode) est **écrite dans la matière**, à la main. On ne rajoute PAS de gros titre en surimpression numérique : le texte du post porte déjà le message. Un titre manuscrit dans la scène suffit.

```
Vertical portrait format, 4:5 ratio, 1080x1350px. A REAL, tangible handmade resource photographed on a desk — the look of an authentic notebook / chalkboard / old manual / paper collage. Absolutely NOT digital design, NOT flat vector, NOT AI-glossy, NOT neon, NOT concept art. It must look physically real, slightly imperfect, human-made.

CHOOSE THE SUPPORT (pick the one that best fits this post):
[ open school notebook / chalkboard / old book page / paper collage / index cards — choose ONE and describe it concretely ]

MATERIAL & TEXTURE (describe like a photographer of real objects):
- Surface: [lined/grid paper cream #faf8f5 aged / dark slate chalkboard / yellowed book paper / mixed collage papers]
- Real imperfections: [slight paper grain, coffee stain ring, folded corner, chalk dust, eraser smudges, tape edges, pin holes]
- Writing instrument: [fountain pen ink / ballpoint / colored chalk / pencil] — the AUTHOR'S PRIMARY COLOR appears as the ink or chalk color, the ACCENT as a highlighter or underline
- Lighting: soft natural desk light from one side, gentle real shadows, no harsh studio look

HANDWRITTEN CONTENT (this replaces any digital text overlay):
Everything is written/drawn BY HAND in the scene:
- A handwritten title at the top: "[TITRE COURT MANUSCRIT]"
- The method / steps / list, written as real handwriting with numbers, arrows, small doodles
- Underlines and circles in the accent color on the 2-3 key words
- Margin annotations, a small sketch or diagram if relevant
Handwriting must look natural and human — variable slant, real ink weight, NOT a font pretending to be handwriting.

COMPOSITION:
- The resource fills most of the frame, shot slightly from above (flat-lay) or at a natural reading angle
- Optional real objects around: a pen resting on the page, a cup edge, a paperclip, tape — grounds it in reality
- Depth: shallow, like a phone photo of a real desk

COLOR (from profile palette, applied physically):
- Ink / chalk main color: [PRINCIPALE HEX]
- Highlight / underline accent: [ACCENT HEX] used on ONE or TWO words only
- Paper / board background: [warm cream OR dark slate OR yellowed]
Never a flat digital color fill — colors come from real writing tools and paper.

SIGNATURE:
"[SIGNATURE DU PROFIL]" written small and discreet in a bottom corner, by hand, or omitted if none.

QUALITY:
Real photographic texture, believable shadows and highlights, slight imperfection everywhere. The viewer should think "someone actually made this by hand", not "an AI generated a clean graphic".

CONTENT TO RENDER:
Support chosen: "[cahier / tableau / manuel / collage]"
Handwritten title: "[TITRE]"
Steps / list content: "[LISTE DES ÉLÉMENTS À ÉCRIRE À LA MAIN]"
Key words to underline in accent: "[MOTS]"
Ink/chalk color: [HEX], accent: [HEX], surface: [description]
```

---

## TYPE 2 — Photographie réelle qui interpelle

**Concept :** une image qui **ressemble à une vraie photographie prise par un humain**, jamais à un rendu IA. Le TYPE 2 réussit à deux conditions, et les DEUX sont non-négociables :

1. **Le photoréalisme** — l'image doit être indiscernable d'une vraie photo. C'est technique, pas décoratif : un appareil, une focale, une ouverture, une lumière, un grain. On décrit comme un photographe, pas comme un illustrateur.
2. **La contradiction visuelle forte** — le cœur du post. Une chose qui cloche assez pour arrêter le pouce sur le scroll. Pas un décor joli : un paradoxe. Si l'idée d'image "ne dit rien", elle est ratée.

### Étape A — Fabriquer la contradiction (à faire AVANT d'écrire le prompt)

Ne jamais se contenter d'un objet posé joliment (un livre sur un bureau ne dit rien). Il faut un **court-circuit visuel** : deux réalités qui ne devraient pas cohabiter dans le même cadre, et qui, mises ensemble, racontent l'idée du post sans un mot. Partir de l'idée centrale du post, puis passer par UN de ces cinq leviers pour la rendre étrange :

1. **Anachronisme** — un objet d'une époque fait le geste d'une autre (une plume trempée dans un port USB, une tablette d'argile qui affiche du texte lumineux, un scribe médiéval devant un écran noir).
2. **Substitution de matière** — remplacer la matière attendue par une autre (une page dont les lettres sont en cendre / en eau / en fumée, un cerveau tricoté en laine, un livre qui coule comme du sable).
3. **Échelle impossible** — un rapport de taille qui ne devrait pas exister (une bibliothèque entière tenant dans une goutte d'eau, une main géante refermant un horizon comme une page).
4. **Geste qui contredit le décor** — une action humaine qui jure avec le lieu (semer des lettres dans un champ labouré, arroser un clavier comme une plante, éteindre une étoile au bout des doigts).
5. **Deux temps dans un cadre** — le même sujet montré à deux états incompatibles au même instant (une bougie et son écran, une moitié de page manuscrite / moitié pixelisée qui se désagrège).

La contradiction doit être **spécifique à CE post**, visuellement lisible en 1 seconde, et jamais gadget : elle porte la thèse. Écris-la en une phrase avant de continuer. Test : si on retire le mot "IA" du contexte, l'image intrigue-t-elle encore ? Si oui, c'est bon.

### Étape B — Le gabarit de prompt (optimisé GPT Image)

GPT Image répond bien à un prompt en **prose descriptive dense**, structuré, sans pondérations (`::`) ni paramètres. On empile les précisions concrètes : matière, lumière, optique. On nomme explicitement ce qu'on NE veut PAS (rendu 3D, néon, glossy). On place la contradiction en tête.

```
A photorealistic vertical photograph, 4:5 aspect ratio, 1080x1350px. Shot on a full-frame DSLR (Canon EOS R5), 50mm f/1.8 lens, shallow depth of field. Natural available light, realistic film grain, true-to-life color, authentic lens characteristics. This must look like a genuine unretouched photograph taken by a human photographer — absolutely NOT a 3D render, NOT concept art, NOT digital illustration, NOT neon, NOT glossy CGI, NOT AI-smooth. No plastic skin, no over-sharpening, no HDR look.

THE VISUAL CONTRADICTION (the heart of the image — it must stop the scroll):
[UNE PHRASE PRÉCISE décrivant le court-circuit visuel choisi à l'étape A — les deux réalités qui cohabitent et ce que ça raconte]

SCENE, described like a real photographer:
- Setting: [lieu réel plausible — bureau près d'une fenêtre, rue, atelier, paysage, gros plan de mains]
- Main subject, sharp and central: [l'objet / le geste concret au cœur du cadre]
- The strange element that creates the paradox, rendered so it looks physically real and not cartoonish: [le détail qui cloche, décrit avec sa matière et sa texture]
- Supporting details that ground it in reality: [1-2 objets réels autour — une tasse, un fil, de la poussière]

LIGHT (what sells the realism):
- [Golden-hour warm side light / soft overcast window light / hard single-source] with a real sun reflection or gentle lens flare catching one edge
- Directional shadows with believable falloff, subtle ambient bounce
- Faint dust or haze in the light beam if the scene allows

OPTICS & TEXTURE:
- Shallow depth of field: subject in crisp focus, background melting into soft bokeh
- Fine natural film grain, micro-contrast, real micro-textures (skin pores, paper fiber, brushed metal, condensation, fabric weave)
- Framing slightly off-center, imperfect, as if a person handheld the shot

COLOR FROM THE AUTHOR'S PALETTE — applied through REAL objects and light, never as a filter:
- One tangible object or a real colored light source carries the PRIMARY color [PRINCIPALE HEX]
- A secondary accent [ACCENT HEX] appears on one small real detail
- The rest of the frame stays naturally colored. No global color grade, no duotone.

TEXT: none by default (the LinkedIn caption carries the words). Only if it genuinely strengthens the shot, add one short discreet line in [POLICE TITRE], integrated like real signage in the scene.

SIGNATURE: "[SIGNATURE DU PROFIL]" tiny and discreet in a bottom corner, low opacity — or omitted entirely if the profile has none.

The final image should make a viewer pause because it is genuinely beautiful AND something in it is quietly impossible. Realism first, contradiction second, meaning third.
```

**Rappel de rédaction :** remplir chaque crochet avec du concret spécifique au post. Un prompt TYPE 2 vague produit une image fade — la richesse des matières et la précision de la contradiction font toute la différence.

### Étape C — Contrôle de vraisemblance (obligatoire, TYPE 2 uniquement)

Le prompt est écrit, mais il n'est PAS encore livrable. Avant de le déposer dans le .docx ou de
l'afficher, le relire une fois contre la liste ci-dessous et le corriger sur place. Ce contrôle
porte sur le TEXTE du prompt, pas sur l'image : il s'agit d'éliminer les ambiguïtés qui, à la
génération, produisent une scène physiquement incohérente ou malhonnête.

Ce contrôle ne s'applique JAMAIS au TYPE 1 (ressource manuscrite), qui reste inchangé.

**1. Continuité des objets traversants.**
Tout objet qui traverse le cadre (câble, corde, fil, faisceau, trace) doit être décrit comme
UNIQUE et CONTINU, avec son point de départ, son trajet complet et son point d'arrivée nommés
dans la même phrase. Sans cela le générateur en produit deux brins déconnectés et le lecteur ne
comprend plus le geste. Écrire "a single unbroken cable running from X, across Y, to Z", jamais
"a cable near X and a hand holding a plug".

**2. Ancrage de l'échelle.**
Si un élément est volontairement hors norme (objet géant, objet miniature), l'ancrer par au
moins DEUX indices de profondeur explicites : voile atmosphérique, baisse de contraste, flou
progressif, occlusion partielle par un élément du décor, ombre portée sur ce décor. Sans ces
indices, un objet géant lointain se lit comme un objet normal au premier plan et le vertige
disparaît.

**3. Cohérence optique de l'élément paradoxal.**
L'élément étrange doit partager le grain, la netteté, la température de lumière et le niveau
d'usure du reste de la scène. Ajouter la consigne explicite : même grain argentique, mêmes
imperfections, pas plus net que le sujet principal. Un élément trop propre trahit le montage.

**4. Une seule source de lumière, des ombres cohérentes.**
Nommer la source unique et sa direction, puis préciser que l'ombre de l'élément paradoxal tombe
dans le même sens que celles du décor. C'est le défaut le plus fréquent et le plus visible.

**5. Lisibilité du geste.**
Une action doit être décrite avec son état d'avancement, pas seulement l'objet tenu. "In the act
of pulling the plug out, the connector already half-withdrawn" plutôt que "holding a plug". Un
geste figé sans direction ne raconte rien.

**6. Honnêteté de l'image.**
Le visuel illustre une idée, il ne documente pas un fait. Vérifier que le prompt ne demande ni
capture d'écran plausible, ni document officiel, ni logo de marque réelle, ni personne réelle
identifiable, ni mise en scène qui pourrait passer pour une photo de presse authentique d'un
événement qui n'a pas eu lieu. En cas de doute, retirer l'élément. Un post sourcé n'a pas besoin
d'une image qui ment.

**7. Survie au recadrage 4:5.**
L'élément qui porte la contradiction doit être décrit comme situé dans la moitié centrale du
cadre. LinkedIn rogne par le haut et par le bas : un paradoxe placé en bordure disparaît du fil.

**Test final avant livraison.** Décrire la scène corrigée à voix haute en une phrase. Si cette
phrase contient un "et puis aussi" ou une hésitation sur ce qu'on regarde, la scène est
surchargée : retirer un élément plutôt qu'en ajouter un. Puis seulement, livrer le prompt.

---

---

## Règles absolues

1. **Deux types uniquement.** TYPE 1 (manuscrit) ou TYPE 2 (photo réelle) — pas de troisième option, pas de retour au style concept-art néon.
2. **Ça ne doit jamais sentir l'IA.** Texture réelle, imperfections, lumière naturelle. On fuit le lisse, le néon, la matrice, le rendu 3D glossy.
3. **TYPE 1 = tout est fait main.** Le texte vit dans la matière (encre, craie, collage), pas en surimpression numérique.
4. **TYPE 2 = vraie photo + contradiction FORTE.** Les deux ensemble : specs photo béton (appareil, focale, ouverture, lumière, grain — indiscernable d'une vraie photo) ET un court-circuit visuel spécifique au post (voir étape A : anachronisme, substitution de matière, échelle impossible, geste qui contredit le décor, deux temps dans un cadre). Un objet posé joliment qui "ne dit rien" est un échec. Reflet de soleil / lumière naturelle obligatoire.
5. **Texte non systématique.** Sur ressource : déjà écrit à la main dans la scène. Sur photo : seulement si pertinent.
6. **Charte du profil, appliquée physiquement.** Les couleurs viennent d'outils réels (encre, craie, objet, lumière), jamais d'un aplat ou d'un filtre numérique. Au moins deux couleurs du profil par image, en rotation.
7. **Polices du profil** uniquement quand du texte numérique est ajouté (rare, TYPE 2).
8. **Pas de logo imposé** — uniquement la signature discrète du profil, ou rien.
9. **Pas de visages IA ratés** — préférer mains, gestes, silhouettes, objets ; un vrai visage seulement s'il est photoréaliste et de dos / de profil / partiel.
10. **Format 4:5 vertical (1080x1350px)** — toutes les images, TYPE 1 comme TYPE 2. Ratio portrait qui occupe le plus de surface dans le fil LinkedIn. Ne jamais générer en carré 1:1.
11. **Lisibilité mobile** — tout texte manuscrit ou ajouté reste lisible à 400×400px.
12. **Contrôle de vraisemblance avant livraison (TYPE 2 uniquement)** — aucun prompt TYPE 2 n'est livré sans être passé par l'étape C. Continuité des objets traversants, ancrage de l'échelle, cohérence optique et lumineuse, lisibilité du geste, honnêteté de la scène, survie au recadrage 4:5. Le TYPE 1 n'est jamais soumis à ce contrôle.
