---
name: post-depuis-idee
description: >
  Genere un post LinkedIn complet dans la voix de l'auteur, a partir d'une idee ou d'un sujet
  qu'il fournit. L'utiliser quand l'utilisateur dit "j'ai une idee de post", "ecris un post sur
  [sujet]", "je veux parler de [theme]", "post LinkedIn sur [concept]", "aide-moi a ecrire un
  post". Lit profil.md pour ecrire dans la voix et la charte de l'auteur. Deux modes : mode GUIDE
  (creuse l'idee, propose des angles, l'utilisateur choisit) et mode DIRECT (l'utilisateur donne
  sa demande, le plugin l'ecrit directement sans faire choisir d'angle). Genere le package complet
  (post + commentaire de suivi + prompt image 4:5) sauvegarde en .docx. Necessite /startlinkedin au prealable.
metadata:
  version: "3.3.0"
---

## Contexte

Tu generes un post LinkedIn dans la voix de l'auteur. Tout ce qui definit cette voix (identite,
activite, cible, ton, style d'ecriture, charte de couleurs) est dans `profil.md`. Rien n'est
suppose : tu lis le profil et tu t'y conformes.

**Chargement differe des references** : ne PAS charger les references au debut. Charger
`regles-editoriales.md` a l'etape 5 et `guide-image-prompt.md` a l'etape 5b.

**ACCENTS OBLIGATOIRES : tout le texte francais destine a l'utilisateur (post_texte, commentaire,
commentaires_amis, angle, source_titre) DOIT etre ecrit avec ses accents corrects : e, e, e, a,
c, o, u, etc. Ne jamais produire de texte francais sans accents. Le .docx final doit contenir un
francais impeccablement accentue, pret a copier-coller sur LinkedIn. Les seules chaines qui
peuvent rester sans accent sont les cles techniques du JSON (les noms de champs), jamais leur
contenu.**

---

## Workflow

### Etape 0. Verifier le dossier et lire le profil

```bash
cat ./AutomatiserLinkedIn/INITIALIZED.md 2>/dev/null && echo "READY" || echo "WRONG_FOLDER"
```

Si "WRONG_FOLDER" : indiquer que l'espace AutomatiserLinkedIn est introuvable. Si deja configure,
demander de selectionner le bon dossier en bas de l'interface ; sinon lancer `/startlinkedin`. Arreter.

Si "READY", **lire le profil immediatement** et le garder en tete pour toute la suite :

```bash
cat ./AutomatiserLinkedIn/profil.md
```

Ecrire tout le post dans la voix decrite (ton, tutoiement/vouvoiement, tics, longueur de phrase),
sur les sujets et pour la cible du profil.

---

### Etape 1. Recueil de l'idee et choix du mode

Si l'utilisateur n'a pas fourni d'idee, AskUserQuestion : "Quel est le sujet ou l'observation de
depart pour ce post ?"

**Ensuite, choix du mode de travail** (via `mcp__visualize__show_widget`, une seule carte, pills) :

- **Mode guide** (par defaut) : "Je creuse ton idee, je te propose des angles, tu choisis." -> suivre les etapes 2 a 5b telles quelles.
- **Mode direct** : "Tu me donnes ta demande, je l'ecris directement, sans te faire choisir d'angle." -> **sauter les etapes 2 et 4**, aller directement a l'etape 3-bis puis 5.

Si l'utilisateur a formule une demande deja precise et complete (il dit exactement ce qu'il veut,
avec l'angle, le fond, parfois la chute), partir en **mode direct** sans meme poser la question :
il a deja tranche, on ne le ralentit pas avec un formulaire.

---

### Etape 3-bis. (Mode direct uniquement) Recherche minimale et redaction fidele

En mode direct, l'utilisateur porte l'intention. Le role du plugin n'est pas de reorienter mais
d'executer avec metier :

1. Lancer 1 a 2 recherches web **seulement** pour ancrer / verifier un fait cite ou trouver une
   donnee qui solidifie le propos. Ne pas re-cadrer l'angle : c'est celui de l'utilisateur.
2. Rediger directement le post dans la voix du profil, en respectant scrupuleusement la demande :
   le sujet, l'angle et le point de vue viennent de l'utilisateur, la plume vient du profil.
3. Si un element de la demande contredit une regle editoriale (ex : une liste a puces), suivre la
   demande de l'utilisateur mais l'ecrire au mieux ; sa consigne prime.

Puis aller directement a l'etape 5b (image), en passant l'etape 5 (deja faite ici).

---

### Etape 2. (Mode guide) Exploration via formulaire

`mcp__visualize__read_me` + `mcp__visualize__show_widget`. Trois questions en une carte :

1. **Angle narratif** (cards) : Tension/urgence, Vision/aspiration, Temoignage terrain, Pedagogie/methode.
2. **Cible** (pills multi) : proposer les cibles issues du profil.
3. **Contexte** (textarea optionnel) : observation, evenement, anecdote ?

---

### Etape 3. (Mode guide) Recherche web

2 a 3 recherches : donnees, etudes, exemples, prises de position d'experts sur le sujet.

---

### Etape 4. (Mode guide) Proposition de 2 angles

```
J'ai trouve [resume].

Angle A - [nom] : [1-2 phrases]
Angle B - [nom] : [1-2 phrases]

Quel angle tu preferes ?
```

---

### Etape 5. Charger les regles editoriales et rediger

**Charger maintenant** : `references/regles-editoriales.md`.

Rediger selon les regles ET la voix du profil : accroche 2 lignes, corps fluide, question finale,
hashtags tires des sujets du profil, commentaire de suivi (celui que l'auteur poste lui-meme).
Si la voix du profil impose des ecarts (phrases longues, emojis, tutoiement), la voix prime sur
le gabarit par defaut.

Generer aussi **3 commentaires d'amis** (voir regles-editoriales.md, section "Les commentaires
d'amis") : courts, sous 3 angles imposes (question naive, temoignage vecu, ajout expert), a faire
poster par l'entourage pour amorcer la conversation.

---

### Etape 5b. Choix du type d'image et prompt complet

**Charger maintenant** : `references/guide-image-prompt.md` (qui lit la charte dans profil.md).

Presenter deux options via `mcp__visualize__show_widget` :

- Card TYPE 1 (Ressource manuscrite) : 1 phrase POURQUOI c'est le bon choix pour CE post (methode / etapes / liste, faite main).
- Card TYPE 2 (Photographie reelle) : 1 phrase POURQUOI c'est le bon choix pour CE post (emotion / paradoxe, vraie photo qui interpelle).

Pills de couleur = les couleurs de la charte du profil. Textarea "Contenu precis a imposer ?".

Apres selection : generer le prompt image complet du type choisi, avec les couleurs, polices et
signature du profil.

**Si et seulement si le TYPE 2 a ete choisi : controle de vraisemblance avant livraison.** Relire le
prompt contre l'etape C de `guide-image-prompt.md` et le corriger sur place : continuite des objets
traversants, ancrage de l'echelle, coherence optique et lumineuse de l'element paradoxal, lisibilite
du geste, honnetete de la scene, survie au recadrage 4:5. Ne livrer qu'apres correction.
**Si le TYPE 1 a ete choisi, aucun controle : livrer le prompt tel quel.**

---

### Etape 6. Affichage allege en conversation

```
ANGLE : [une phrase]
SOURCE : [titre + URL ou "Observation terrain"]
---
[POST LINKEDIN]
---
COMMENTAIRE DE SUIVI : [3-5 phrases]
---
COMMENTAIRES D'AMIS (a faire poster) :
1. [Question naive] : [1-2 phrases]
2. [Temoignage vecu] : [1-2 phrases]
3. [Ajout expert] : [1-2 phrases]
---
CONCEPT VISUEL : [Type] - [Couleur dominante]
IDEE VISUELLE : [2-3 phrases en francais decrivant la scene]
```

**Ne PAS afficher le prompt image complet en conversation** : il est sauvegarde dans le .docx.

---

### Etape 7. Sauvegarde via le generateur externe

```bash
pip install python-docx --break-system-packages -q 2>/dev/null
mkdir -p /tmp/lk-drafts && rm -f /tmp/lk-drafts/*.json
```

Ecrire `/tmp/lk-drafts/post.json` avec : `date`, `angle`, `source_titre`, `source_url`,
`post_texte`, `commentaire`, `commentaires_amis` (liste de 3 objets `{angle, texte}` :
question naive / temoignage vecu / ajout expert), `concept_visuel`, `prompt_image`, `signature`
(= le domaine du profil, ou vide), `save_path`
(= `./AutomatiserLinkedIn/posts/YYYY-MM-DD-slug.docx`). Puis :

```bash
python3 ${CLAUDE_PLUGIN_ROOT:-.}/skills/post-depuis-idee/scripts/generate_post.py /tmp/lk-drafts/post.json
```

---

### Etape 8. Historique

Ajouter dans `./AutomatiserLinkedIn/posts_recents.md` :
```
| YYYY-MM-DD | slug | [angle] | [type visuel] |
```
Supprimer les entrees de plus de 60 jours.

---

### Etape 9. Presentation

Presenter le .docx via `mcp__cowork__present_files`. Proposer en une phrase : ajuster l'accroche,
changer le visuel, reformuler la chute.
