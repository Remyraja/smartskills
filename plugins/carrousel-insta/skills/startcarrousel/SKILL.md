---
name: startcarrousel
description: >
  Initialise l'espace de travail et LA CHARTE d'une marque pour générer des
  carrousels Instagram sur mesure (n'importe quel thème, n'importe quelle
  identité visuelle). À lancer UNE FOIS avant les commandes de génération.
  Déclencher sur "/startcarrousel", "initialise mes carrousels", "configure ma
  marque carrousel", "setup carrousel", "prépare mes carrousels Insta", ou avant
  la première utilisation de carrousel-auto / carrousel-guide. Ce skill demande
  dans le chat le nom de la marque, le thème et le ton, les couleurs, les
  polices et le logo, puis enregistre tout dans le dossier de travail pour que
  les deux autres skills réutilisent cette charte à chaque fois.
---

# startcarrousel : initialiser la marque et la charte

Ce skill prépare tout ce qu'il faut pour produire des carrousels Instagram
cohérents, quelle que soit la marque : il collecte l'identité (nom, thème, ton,
couleurs, polices, logo) dans le chat, puis l'enregistre dans un dossier de
travail. Les skills `carrousel-auto` et `carrousel-guide` liront cette charte
à chaque usage. Ne générer AUCUN carrousel ici.

## Étape 1 : dossier de travail

Demander l'emplacement souhaité ; si aucun dossier n'est connecté, utiliser
`request_cowork_directory`. Y créer un dossier **`Communication Carrousels`**
(le réutiliser s'il existe déjà).

## Étape 2 : recueillir la charte dans le chat

Poser les questions à l'utilisateur, de façon groupée et claire. Recueillir :

1. **Nom de la marque / du compte**.
2. **Thème et sujet** : de quoi parlent les carrousels.
3. **Ton éditorial** : pédagogique, fun, expert, inspirant, direct... (sert à
   écrire les textes).
4. **Couleurs** (codes hex) : couleur du bloc de texte, couleur du texte dans
   ce bloc, couleur du titre posé sur la photo. Proposer des valeurs sobres par
   défaut (bloc `#1D3F57`, texte `#FFFFFF`, titre `#FFFFFF`) si pas d'idée.
5. **Polices** (noms Google Fonts) : une pour le **titre** (police forte,
   condensée : Anton, Bebas Neue, Oswald...), une pour le **corps** (lisible :
   Poppins, Lora, Montserrat, Inter...). Téléchargées automatiquement par nom.
6. **Logo** (optionnel) : si logo, demander de le déposer dans le dossier et
   noter son nom de fichier. Peu importe si le fichier a un fond opaque
   (carré de couleur) ou un vrai fond transparent : `compose.py` détecte et
   corrige automatiquement un fond opposé à la volée. Sans logo, carrousels
   propres sans logo.
7. **Hashtags de base** (optionnel) : 3 à 6 hashtags récurrents.

## Étape 3 : écrire la charte

Créer **`Communication Carrousels/charte.json`** avec ces clés :

```json
{
  "marque": "Nom de la marque",
  "theme": "Le sujet des carrousels",
  "ton": "Le ton editorial",
  "couleur_bloc": "#1D3F57",
  "couleur_texte_bloc": "#FFFFFF",
  "couleur_titre": "#FFFFFF",
  "police_titre": "Anton",
  "police_corps": "Poppins",
  "logo": "mon-logo.png",
  "hashtags": ["#Marque", "#Theme"]
}
```

Si pas de logo, mettre `"logo": ""`. `compose.py` lit couleurs et polices depuis
ce fichier ; les autres champs (marque, thème, ton, hashtags) guident l'écriture
des textes et de la légende.

## Étape 4 : mémoire et clé Pexels

- Créer **`memoire_posts.md`** (si absent) :
  ```
  # Memoire des posts - Carrousels

  Avant chaque nouveau post, relire ce tableau et écarter les sujets déjà traités.

  | Date | Sujet | Slides | Dossier | Sources |
  |------|-------|--------|---------|---------|
  ```
- Créer **`carrousels/`**.
- Créer **`pexels_key.txt`** en copiant `${CLAUDE_PLUGIN_ROOT}/assets/pexels_key.txt`
  et inviter à y coller sa clé Pexels (optionnel). Ne pas coller la clé dans le chat.

## Étape 5 : confirmer

Récapituler la charte (marque, thème, couleurs, polices, logo oui/non) et
indiquer que `carrousel-auto` et `carrousel-guide` sont prêts. Rappeler que le
placement du texte sur chaque photo sera mesuré automatiquement à chaque
génération (script `analyze_creux.py`), pas deviné à l'œil.


## Voile de charte optionnel (v2.1)

Proposer a l'utilisateur d'ajouter un leger voile aux couleurs de sa marque sur
les photos (harmonie + contraste du texte blanc). Si oui, ajouter a
`charte.json` :

```json
  "filtre_hexs": ["#COULEUR1", "#COULEUR2", "#COULEUR3"],
  "filtre_force": 0.22
```

`filtre_hexs` = 1 a 3 couleurs du degrade (souvent les couleurs principales de
la charte). `filtre_force` = intensite de 0 (aucun) a 1 (fort), 0.22 conseille.
Laisser `filtre_hexs` vide ou absent pour aucun voile.

## Regles de mise en page permanentes (v2.1)

- **Slide 1 = couverture** : logo + titre uniquement, jamais de bloc de corps.
- **Logo** : toujours pose net, sans chip ni ombre (le champ `logo_chip` du
  plan est ignore par compose.py).
