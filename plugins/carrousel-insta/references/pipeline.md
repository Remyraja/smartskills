# Pipeline technique commun : carrousel Instagram sur mesure

Cœur technique partagé par les commandes `carrousel-auto` et `carrousel-guide`.
Le carrousel est une **mini histoire de 3 à 10 slides** sur le **thème de la
marque** (défini dans `charte.json`), livrée en **fichiers JPG 1080 x 1350**
prêts à publier, aux **couleurs et polices de la marque**.

## La charte pilote tout (charte.json)

Avant toute génération, lire `Communication Carrousels/charte.json` :

- `marque`, `theme`, `ton` : guident l'écriture des textes et de la légende.
- `couleur_bloc`, `couleur_texte_bloc`, `couleur_titre` : passées au script.
- `police_titre`, `police_corps` : noms Google Fonts, téléchargées à la volée.
- `logo` : nom du fichier logo déposé par l'utilisateur (ou vide).
- `hashtags` : hashtags récurrents de la marque.

C'est `compose.py --charte <chemin charte.json>` qui applique couleurs et
polices. On ne code jamais une couleur ou une police en dur.

## Charte et mise en page (gérée par le script)

- Format **4:5, 1080 x 1350 px**, identique pour toutes les slides.
- **Texte posé sur la photo, dans les zones calmes mesurées automatiquement**
  (voir « Placement du texte : mesure obligatoire » plus bas) :
  - **Titre** : police de titre de la charte, CAPITALES, couleur `couleur_titre`.
  - **Corps** : police de corps de la charte, **3 lignes maximum**. Par défaut
    dans un **bloc arrondi opaque** de couleur `couleur_bloc`, texte
    `couleur_texte_bloc` (le bloc opaque garantit la lisibilité sur toute
    photo) ; peut aussi flotter directement sur la photo sans bloc
    (`body_bubble: false`) si la zone mesurée est assez calme. Un corps vide
    (`""`) n'affiche rien du tout.
- **Logo** : si `charte.logo` est défini, le fichier déposé par l'utilisateur
  dans le dossier de travail, posé en haut (couverture + clôture), passé via
  `--logo`. Posé par défaut avec une **ombre portée douce** (pas de chip/
  pastille pleine) ; un chip sombre semi-opaque n'est activé que si la mesure
  automatique indique une zone chargée (`logo_chip: true`). Si le fichier logo
  a un fond opaque (carré de couleur au lieu d'une transparence), il est
  automatiquement "dékeyé" par le script. **Utiliser uniquement ce fichier,
  jamais recréer ou inventer un logo.** Sans logo, le carrousel se fait
  proprement sans logo.
- **Photo** : évocatrice, une **photo différente par slide**, toutes cohérentes.

## Placement du texte : mesure obligatoire (ne jamais deviner à l'œil)

Deviner à l'œil où poser le titre, le corps ou activer un chip sous le logo
crée des superpositions (ex. titre collé sur un visage). C'est **interdit**.

Avant de remplir `plan.json`, sur les photos DÉJÀ choisies pour ce carrousel,
lancer :

```bash
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/analyze_creux.py" \
  01.jpg cover 02.jpg body 03.jpg body 04.jpg body 05.jpg body 06.jpg closing
```

(un couple `fichier variante` par slide, variante = `cover` / `body` /
`closing`). Le script fait un crop 1080x1350 identique au rendu final,
détecte les bords (zones visuellement chargées) sur les zones exactes où le
texte sera posé, applique une **marge de confiance** (ne dévie de la position
par défaut — cover=bas, body/closing=haut — que si l'écart entre le haut et
le bas est net ; sur une quasi-égalité, garde le défaut plutôt que de suivre
un signal peu fiable), et renvoie directement `title_pos`, `body_pos` et
`logo_chip` prêts à coller dans `plan.json`. Ne jamais fournir à `plan.json`
des valeurs estimées visuellement : uniquement la sortie de ce script.

## Slide de clôture : titre + logo, pas de texte de corps

Sur la dernière slide (`variant: "closing"`), ne pas imposer de texte de
corps. Mettre `"body": ""` dans `plan.json` pour cette slide : seuls le titre
(la chute) et le logo doivent apparaître visuellement. L'appel à suivre le
compte, s'il y en a un, doit passer par la légende Instagram, pas par un
texte surimposé sur la dernière image.

## Arc narratif (une slide = un temps)

1. **Couverture = HOOK** : une accroche qui intrigue (logo si défini).
2. **Le cœur** : l'information ou le message principal, clair et net.
3. **Pourquoi / comment** : l'explication simple.
4. **Le détail marquant** : un chiffre, une comparaison, une précision.
5. **Mise en perspective** : anecdote, « et ce n'est pas tout », ouverture.
6. **Clôture** : la chute (titre seul + logo, voir règle ci-dessus).

Condenser ou développer selon le sujet (3 à 10 slides). Titre **6 mots max**,
orthographe vérifiée ; corps **3 lignes courtes max** ; enchaînement logique.
Écrire dans le **ton** de la marque. **Aucun tiret cadratin.**

## Slide 1 = HOOK (obligatoire)

Le titre de couverture doit **donner envie de swiper** : question intrigante,
affirmation contre-intuitive, mini-mystère, promesse. 6 mots max, sans tout
révéler, sans putaclic mensonger.

## Règles non négociables

1. **Anti-désinformation** : tout fait présenté comme vrai doit avoir **2
   sources crédibles indépendantes** (presse établie, institution, revue
   scientifique, encyclopédie sérieuse). Vérifier avant de publier, rejeter un
   fait non sourcé. (Pour un contenu d'opinion ou de marque, rester honnête et
   ne rien affirmer de faux.)
2. **Pas d'invention** : ni chiffre, ni citation, ni source, ni logo inventés.
   En cas de doute, formuler prudemment ou remplacer.
3. **Citer les sources** à la fin (liens de vérification) quand il y a des faits.
4. **Pas de placement de texte à l'œil** : toujours passer par
   `analyze_creux.py` (voir plus haut).

## Veille des sujets (si aucun sujet fourni)

Recherche web dans le **thème de la marque** (charte). Adapter les requêtes au
thème (ex. pour un thème science : `fait scientifique surprenant` ; pour
l'immobilier : `tendance immobilier 2026` ; etc.), en français et en anglais.
Proposer des sujets pertinents et, si ce sont des faits, vérifiés (2 sources).
Lire `memoire_posts.md` pour ne pas refaire un sujet déjà publié.

## Photos : Pexels

À partir d'un **ID** Pexels : `https://images.pexels.com/photos/{ID}/pexels-photo-{ID}.jpeg?auto=compress&cs=tinysrgb&w=1600`.
Procédure : trouver des photos liées au sujet (recherche `site:pexels.com [sujet
en anglais]` ou API si `PEXELS_API_KEY`), récupérer l'ID, télécharger (vérifier
code 200 + JPEG). **Vérifier visuellement** chaque photo. Varier les cadrages,
garder la cohérence d'ambiance.

### Finesse de sélection (IMPORTANT)
Ne pas faire « titre -> mot-clé -> première image ». Pour chaque slide :
- **Fiche photo** : ce qui doit être visible (image évocatrice du sujet), pas le
  texte de la slide. Ne pas chasser un sujet trop précis et introuvable : prendre
  une belle image générique cohérente.
- **8 à 15 candidats**, puis choix à la vue avec `scripts/find_photos.py`
  (planche `_candidates.jpg`).
- **Critères** : image nette et évocatrice, zone calme pour le texte (vérifiée
  ensuite par `analyze_creux.py`), cohérence d'ambiance sur tout le carrousel,
  variété, orientation verticale de préférence.
- **Rejeter** : illustration/3D/pixel art, flou, sur-filtre, watermark, basse
  résolution, hors sujet.

```bash
PEXELS_API_KEY=xxxx python3 "${CLAUDE_PLUGIN_ROOT}/scripts/find_photos.py" --query "night sky stars" --orientation portrait --n 15 --out cand/slide2
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/find_photos.py" --ids 123,456 --out cand/slide2
```

## Espace de travail et mémoire

Travailler dans **`Communication Carrousels`** (créé par startcarrousel).
1. **Vérifier le dossier** ; sinon demander de le sélectionner
   (`request_cowork_directory`) ou de lancer startcarrousel.
2. **Lire `charte.json`** (couleurs, polices, logo, thème, ton, hashtags).
3. **Lire `memoire_posts.md`** avant de choisir le sujet.
4. **Ranger** dans `carrousels/AAAA-MM-JJ_sujet/`, images numérotées via
   `compose.py --naming num` (`01.jpg`...).
5. **Mettre à jour la mémoire** après génération.

## Génération, propreté et sources

- Choisir les photos, puis lancer `analyze_creux.py` dessus (voir plus haut)
  pour obtenir `title_pos` / `body_pos` / `logo_chip` par slide, à reporter
  dans `plan.json`.
- Sur la slide `closing`, mettre `"body": ""` (voir règle plus haut).
- Générer via `compose.py --charte <chemin charte.json>` (variants `cover`,
  `body`, `closing`), avec `--logo <fichier>` si la charte définit un logo.
- Faire candidats/planches dans un **dossier temporaire séparé**, puis tout
  supprimer : le dossier final ne contient **que** les JPG numérotés.
- **Toujours terminer la réponse par « Sources photos »** : lien Pexels de
  chaque photo retenue (markdown), + sources du sujet + légende au **format
  Instagram** (voir ci-dessous).

## Clé API Pexels : où la mettre

`find_photos.py` cherche la clé : `--key-file` > `PEXELS_API_KEY` >
`pexels_key.txt` (dossier courant) > `Communication Carrousels/pexels_key.txt`.
Recommander de la déposer dans `pexels_key.txt` plutôt que dans le chat.

## Légende Instagram (forme imposée)

La légende suit le format Instagram, aéré et conversationnel, dans le **ton de
la marque** :
1. **Accroche** courte sur la 1re ligne, avec 1 à 2 emojis.
2. (ligne vide)
3. **Corps** : 2 à 4 phrases courtes, ton oral, on parle au lecteur (« vous »),
   0 à 2 emojis.
4. (ligne vide)
5. **Question ou appel** final qui invite à réagir, avec 1 emoji.
6. (ligne vide)
7. **Hashtags** : 4 à 6 en CamelCase (ceux de la charte + ceux du sujet), sur
   une seule ligne.

Règles : emojis dosés (3 à 6 au total), chaleureux, jamais putaclic, aucun tiret
cadratin. Rester factuel sur les faits vérifiés.

## Vérification avant livraison (OBLIGATOIRE)

Avant de livrer, **ouvrir chaque JPG produit (Read) et vérifier** :
- que tous les accents et caractères français sont correctement rendus sur le
  titre ET dans le bloc de corps : é è ê ë à â ç î ï ô ù û œ, apostrophes,
  « ? » « ! ». Si un accent est absent, déformé ou remplacé par un carré,
  **régénérer la slide** (corriger le texte ou la police) avant de livrer.
- qu'aucun texte ne recouvre un élément important de la photo (visage, sujet
  principal) : si c'est le cas, la mesure `analyze_creux.py` a probablement
  été ignorée ou mal reportée — corriger `plan.json` et régénérer.
- que la slide `closing` n'affiche bien que le titre et le logo (pas de texte
  de corps résiduel).

Ne jamais livrer un visuel qui échoue à l'un de ces contrôles.
