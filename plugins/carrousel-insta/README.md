# Carrousel Insta (v2.1)

## Nouveautes v2.1

- **Slide 1 (couverture) epuree.** La slide de couverture affiche desormais
  UNIQUEMENT le logo et le titre, jamais de bloc de texte de corps (meme
  logique que la slide de cloture). Tout chiffre ou fait a annoncer passe en
  slide 2 ou dans la legende. Regle appliquee en dur par compose.py
  (variant "cover" -> body force a vide).
- **Logo toujours pose net.** Plus aucun chip sombre ni ombre portee derriere
  le logo (rendu peu flatteur sur un logo a coins colores ou fond sombre).
- **Voile de charte optionnel sur les photos.** Un leger degrade aux couleurs
  de la marque peut etre pose sur chaque photo pour l'harmonie visuelle et le
  contraste du texte blanc. Active via deux champs de charte.json :
  `"filtre_hexs": ["#RRGGBB", ...]` (couleurs du degrade) et
  `"filtre_force": 0.22` (intensite, 0 a 1). Si `filtre_hexs` est absent ou
  vide, aucune teinte n'est appliquee (comportement neutre par defaut).


Plugin de génération de carrousels Instagram sur mesure, édité par SmartView.
Il produit une mini histoire de 3 à 10 visuels JPG 1080x1350 prêts à publier,
aux couleurs, polices et logo de VOTRE marque, sur le thème de votre choix.

Chaque utilisateur configure sa propre charte une fois, puis génère autant de
carrousels qu'il veut, en mode automatique ou guidé.

## Nouveautés v2

Cette version corrige plusieurs défauts de mise en page identifiés à l'usage :

- **Logo sans pastille blanche.** Le logo n'est plus posé sur un chip blanc
  plein par défaut : une ombre portée douce (glow flou) l'accompagne à la
  place. Un chip sombre semi-opaque n'apparaît que si la zone sous le logo est
  mesurée comme visuellement chargée.
- **Logo à fond opaque détecté et corrigé automatiquement.** Si le PNG de logo
  fourni a un fond plein (carré de couleur au lieu d'une vraie transparence),
  le plugin le détecte et le "dékeye" à la volée pour n'afficher que le
  dessin, sans carré visible.
- **Placement du texte mesuré, jamais deviné.** Un script dédié
  (`analyze_creux.py`) détecte par traitement d'image les zones calmes de
  chaque photo choisie, et en déduit la position du titre, du corps et la
  nécessité ou non d'un chip sous le logo. Une marge de confiance évite de
  basculer le texte sur un signal trop faible (quasi-égalité entre le haut et
  le bas de la photo), ce qui causait des superpositions (ex. titre posé sur
  un visage).
- **Slide de clôture épurée.** Sur la dernière slide, seuls le titre et le
  logo sont affichés : le texte de corps (souvent un appel à suivre le
  compte) n'est plus imposé automatiquement en dessous.

## Composants

| Composant       | Type   | Rôle |
| --------------- | ------ | ---- |
| startcarrousel  | Skill  | Configure la marque : thème, ton, couleurs, polices, logo. À lancer une fois. |
| carrousel-auto  | Skill  | Génère 3 variantes d'un carrousel, sans question, pour choisir. |
| carrousel-guide | Skill  | Génère un carrousel étape par étape, avec choix humain de chaque photo. |
| analyze_creux.py | Script | Mesure les zones calmes de chaque photo et décide du placement (titre/corps/logo). Appelé automatiquement par les deux skills de génération. |
| compose.py      | Script | Compose les visuels finaux à partir du plan et de la charte. |

## Ce qui est personnalisable (charte)

À l'initialisation, vous définissez dans le chat :
- le **nom** de la marque, le **thème** et le **ton** éditorial ;
- les **couleurs** : fond du bloc de texte, texte du bloc, titre ;
- les **polices** (noms Google Fonts) : une pour le titre, une pour le corps,
  téléchargées automatiquement ;
- un **logo** (optionnel) déposé dans le dossier de travail ;
- des **hashtags** récurrents.

Tout est enregistré dans `Communication Carrousels/charte.json` et réutilisé à
chaque génération.

## Mise en place

1. Installer le plugin (fichier `.plugin`).
2. Lancer `/startcarrousel` : Claude vous pose les questions et crée votre
   dossier de travail avec la charte.
3. (Optionnel) Coller une clé API Pexels dans `pexels_key.txt` pour de meilleures
   photos, et déposer votre logo dans le dossier si vous en avez un.

## Usage

- **Automatique** : `/carrousel-auto` (+ un sujet si vous en avez un). Claude
  produit 3 variantes, vous choisissez.
- **Guidé** : `/carrousel-guide`. Vous validez le sujet, la trame, et choisissez
  chaque photo sur une planche de candidats.

## Notes

- Les photos viennent de Pexels (libres de droits), jamais générées.
- Les faits présentés sont vérifiés (2 sources) ; rien n'est inventé.
- Le placement du texte et du logo est mesuré automatiquement sur chaque
  photo choisie, jamais estimé à l'œil.
- Les visuels respectent votre charte et les accents français sont vérifiés
  avant livraison.
