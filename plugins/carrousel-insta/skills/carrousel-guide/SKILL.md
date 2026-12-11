---
name: carrousel-guide
description: >
  Génère un carrousel Instagram aux couleurs et au thème de la marque
  configurée (voir charte.json) en mode guidé, avec des questions à
  l'utilisateur ET un choix humain de chaque image (l'utilisateur choisit la
  photo de chaque slide sur une planche de candidats). Déclencher sur
  "/carrousel-guide", "carrousel guidé", "aide-moi à créer un carrousel",
  "carrousel étape par étape", ou quand l'utilisateur veut valider sujet, trame
  et images avant génération. Nécessite /startcarrousel au préalable.
---

# Carrousel : mode guidé (questions + choix humain des images)

Lire d'abord `${CLAUDE_PLUGIN_ROOT}/references/pipeline.md` et suivre le pipeline.

## Étape 0 — Charger la charte et vérifier le dossier (EN TOUT PREMIER)

1. Vérifier l'accès au dossier **`Communication Carrousels`**. Si on n'y est
   pas, s'arrêter et demander de le sélectionner (`request_cowork_directory`)
   ou de lancer `/startcarrousel`. Ne rien générer avant.
2. Lire **`charte.json`** : marque, thème, ton, couleurs, polices, logo,
   hashtags. Toute la génération respecte cette charte. Si absente, demander de
   lancer `/startcarrousel`.

## Déroulé guidé

1. **Question 1, le sujet** (AskUserQuestion) : « As-tu déjà un sujet ? »
   - « Oui » : demander le sujet, le vérifier (2 sources quand c'est un fait).
   - « Non » : veille dans le **thème de la marque**, puis **Question 2** listant
     3 à 4 sujets pertinents. Lire `memoire_posts.md` et écarter les sujets déjà
     publiés.
2. **Trame** : écrire la trame (3 à 10 slides, arc hook → cœur → explication →
   détail → perspective → clôture), dans le **ton** de la marque. La slide de
   clôture n'a **pas** de texte de corps (voir pipeline). **Question 3** :
   « Cette trame te convient-elle ? » (Valider / Ajuster). Ne pas générer d'image
   avant validation.
3. **Choix humain des images** : pour CHAQUE slide, écrire une fiche photo,
   récupérer 8 à 15 candidats avec `scripts/find_photos.py` (dossier temporaire),
   **présenter la planche `_candidates.jpg`** à l'utilisateur et **lui demander
   le numéro** voulu. Respecter son choix ; proposer de relancer si rien ne
   convient.
4. **Mesure du placement (obligatoire)** : une fois toutes les photos
   choisies, lancer `scripts/analyze_creux.py` dessus (voir pipeline) pour
   obtenir `title_pos` / `body_pos` / `logo_chip` par slide. Ne jamais deviner
   ces valeurs à l'œil, même après validation humaine des photos.
5. **Génération** : `plan.json` avec les photos choisies et les valeurs
   mesurées à l'étape précédente (`"body": ""` sur la slide de clôture), puis
   `compose.py --charte <chemin charte.json> --naming num` vers
   `carrousels/AAAA-MM-JJ_sujet/` (+ `--logo` si la charte définit un logo).
6. **Propreté** : matériel de travail dans un dossier temporaire séparé,
   supprimé à la fin ; dossier final = uniquement les JPG numérotés.
7. **Mémoire** : ajouter une ligne à `memoire_posts.md`.
8. **Livraison** : slides (fichiers séparés) + **Sources photos** (lien Pexels
   par photo) + sources du sujet + légende Instagram + hashtags (charte + sujet).

Le logo, s'il est défini dans la charte, est celui déposé par l'utilisateur.
Ne jamais inventer logo, source ni chiffre.

> **Légende au format Instagram** : accroche + court paragraphe parlant au
> lecteur + question finale + emojis dosés + ligne de hashtags CamelCase, dans
> le ton de la marque. Voir « Légende Instagram » dans le pipeline.

> **Avant livraison : vérifier.** Ouvrir chaque JPG (Read) et contrôler que
> les accents français (é è ê à ç î ï ô ù œ, « ? ! »), sur le titre comme dans
> le bloc, sont correctement affichés ; qu'aucun texte ne recouvre le sujet
> principal de la photo ; que la slide de clôture n'affiche que titre + logo.
> Régénérer toute slide qui échoue à l'un de ces contrôles.
