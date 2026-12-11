---
name: carrousel-auto
description: >
  Génère automatiquement, sans aucune question, TROIS variantes d'un même
  carrousel Instagram aux couleurs et au thème de la marque configurée (voir
  charte.json), afin que l'utilisateur choisisse. Chaque variante est un
  carrousel complet de 3 à 10 visuels JPG 1080x1350 habillés. Déclencher sur
  "/carrousel-auto", "carrousel auto", "génère un carrousel en automatique", ou
  quand l'utilisateur fournit un sujet et veut des propositions directes. Si un
  sujet est donné, l'utiliser ; sinon faire une veille et choisir le sujet le
  plus solide dans le thème de la marque. Nécessite /startcarrousel au préalable.
---

# Carrousel : mode automatique (3 variantes, sans question)

Lire d'abord `${CLAUDE_PLUGIN_ROOT}/references/pipeline.md` et suivre tout le
pipeline. Ce mode ne pose aucune question : il décide et produit.

## Étape 0 — Charger la charte et vérifier le dossier (EN TOUT PREMIER)

1. Vérifier l'accès au dossier **`Communication Carrousels`**. Si on n'y est
   pas, s'arrêter et demander de le sélectionner (`request_cowork_directory`)
   ou de lancer `/startcarrousel`. Ne rien générer avant.
2. Lire **`charte.json`** : marque, thème, ton, couleurs, polices, logo,
   hashtags. Toute la génération respecte cette charte. Si `charte.json` est
   absent, demander de lancer `/startcarrousel`.

## Déroulé (aucune question)

1. **Sujet** : si fourni, le vérifier (2 sources quand c'est un fait) ; sinon,
   veille dans le **thème de la marque** (charte) et choix automatique du sujet
   le plus solide et pertinent. Lire `memoire_posts.md` et écarter un sujet déjà
   publié.
2. **Trame** : 3 à 10 slides selon l'arc narratif du pipeline (hook, cœur,
   explication, détail, perspective, clôture). Écriture dans le **ton** de la
   marque. Commune aux 3 variantes. La slide de clôture n'a **pas** de texte de
   corps (voir pipeline).
3. **Photos** : fiche photo évocatrice par slide, candidats via
   `scripts/find_photos.py`, sélection automatique selon les critères du pipeline.
4. **Mesure du placement (obligatoire)** : sur les photos retenues pour
   CHAQUE variante, lancer `scripts/analyze_creux.py` (voir pipeline) pour
   obtenir `title_pos` / `body_pos` / `logo_chip` par slide. Ne jamais deviner
   ces valeurs à l'œil.
5. **Trois variantes** : 3 carrousels complets du même sujet, chacun avec un jeu
   de photos DIFFÉRENT et cohérent, dans
   `carrousels/AAAA-MM-JJ_sujet/variante-1|2|3/`, images générées avec
   `compose.py --charte <chemin charte.json> --naming num` (+ `--logo` si la
   charte définit un logo), à partir d'un `plan.json` rempli avec les valeurs
   mesurées à l'étape précédente et `"body": ""` sur la slide de clôture.
6. **Propreté** : candidats/planches dans un dossier temporaire séparé,
   supprimés à la fin ; chaque `variante-N/` ne contient que les JPG numérotés.
7. **Mémoire** : ajouter une ligne à `memoire_posts.md`.
8. **Livraison** : présenter les **3 variantes** (fichiers séparés), inviter à
   choisir, et terminer par **Sources photos** (lien Pexels par photo) +
   sources du sujet + légende Instagram + hashtags (ceux de la charte + du sujet).

Le logo, s'il est défini dans la charte, est celui déposé par l'utilisateur dans
le dossier de travail. Ne jamais inventer logo, source ni chiffre.

> **Légende au format Instagram** : accroche + court paragraphe parlant au
> lecteur + question finale + emojis dosés + ligne de hashtags CamelCase, dans
> le ton de la marque. Voir « Légende Instagram » dans le pipeline.

> **Avant livraison : vérifier.** Ouvrir chaque JPG (Read) et contrôler que
> les accents français (é è ê à ç î ï ô ù œ, « ? ! »), sur le titre comme dans
> le bloc, sont correctement affichés ; qu'aucun texte ne recouvre le sujet
> principal de la photo ; que la slide de clôture n'affiche que titre + logo.
> Régénérer toute slide qui échoue à l'un de ces contrôles.
