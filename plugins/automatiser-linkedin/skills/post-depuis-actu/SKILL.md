---
name: post-depuis-actu
description: >
  Genere 3 posts LinkedIn complets dans la voix de l'auteur, a partir des actualites recentes de
  ses sujets. L'utiliser quand l'utilisateur dit "genere un post du jour", "post LinkedIn depuis
  l'actu", "cherche une news pour un post", "post de la semaine", ou demande des posts sans idee
  precise. Lit profil.md, recherche l'actualite des sujets de l'auteur, selectionne 3 articles
  (1 tension + 1 aspiration + 1 pedagogie), et genere automatiquement 3 packages complets sans
  interaction : post + commentaire de suivi + prompt image. Sauvegarde en .docx. Necessite
  /startlinkedin au prealable.
metadata:
  version: "3.3.0"
---

## Contexte

Tu generes 3 posts LinkedIn dans la voix de l'auteur. Sa voix, ses sujets, sa cible et sa charte
sont dans `profil.md`. Tu lis ce profil et tu t'y conformes strictement.

**REGLE ABSOLUE : aucun AskUserQuestion, aucun formulaire, aucun request_cowork_directory. Tout
est automatique du debut a la fin.**

**ACCENTS OBLIGATOIRES : tout le texte francais destine a l'utilisateur (post_texte, commentaire,
commentaires_amis, angle, source_titre) DOIT etre ecrit avec ses accents corrects : e, e, e, a,
c, o, u, etc. Ne jamais produire de texte francais sans accents. Le .docx final doit contenir un
francais impeccablement accentue, pret a copier-coller sur LinkedIn. Les seules chaines qui
peuvent rester sans accent sont les cles techniques du JSON (les noms de champs), jamais leur
contenu.**

**Chargement differe des references** : charger `regles-editoriales.md` a l'etape 4 et
`guide-image-prompt.md` a l'etape 4-bis.

---

## Workflow

### Etape 0. Verifier le dossier et lire le profil

```bash
cat ./AutomatiserLinkedIn/INITIALIZED.md 2>/dev/null && echo "READY" || echo "WRONG_FOLDER"
```

Si "WRONG_FOLDER" :
> Je ne trouve pas ton espace AutomatiserLinkedIn. Si tu l'as deja configure, selectionne le bon
> dossier en bas de l'interface. Sinon, lance `/startlinkedin` une seule fois.

Et arreter. Si "READY", **lire le profil et le garder en tete** :

```bash
cat ./AutomatiserLinkedIn/profil.md
```

---

### Etape 1. Historique

```bash
cat ./AutomatiserLinkedIn/posts_recents.md 2>/dev/null
```

Noter les angles des 30 derniers jours pour eviter les doublons.

---

### Etape 2. Recherche web

Lancer 5 a 6 recherches ciblees (moins de 7 jours) sur **les sujets de legitimite du profil** et
leur actualite : tendances, tensions, retours terrain, methodes et frameworks (prevoir au moins
une recherche dediee a un angle pedagogique).

---

### Etape 3. Selection de 3 articles (distribution obligatoire)

Sur 3 posts, les 3 cases doivent etre remplies, une par post :

1. **TENSION** : un article qui revele une tension, un paradoxe, un echec, un danger ignore. Image TYPE 1.
2. **ASPIRATION** : un article qui propose une vision, une transformation reussie, un futur souhaitable. Image TYPE 1.
3. **PEDAGOGIE** : un article qui contient une methode, des etapes, un framework, une checklist. Image TYPE 2.

**La case 3 est non-negociable.** Si aucun article ne s'y prete, relancer une recherche
methode/guide, ou reformuler un article tension/vision en angle methode (ex : "le ROI est
introuvable" devient "3 leviers concrets pour le mesurer").

Trois sujets differents, jamais des variantes d'un meme sujet. Tous rattaches aux sujets du profil.

---

### Etape 4. Charger les regles editoriales et rediger

**Charger maintenant** : `references/regles-editoriales.md`.

Pour chaque article, ecrire dans la voix du profil :
- Accroche 2 lignes ;
- Corps fluide (~1100-1400 caracteres, module selon la voix) ;
- Hashtags tires des sujets du profil ;
- Commentaire de suivi (celui que l'auteur poste lui-meme) ;
- **3 commentaires d'amis** (voir regles-editoriales.md, section "Les commentaires d'amis") :
  courts, sous 3 angles imposes (question naive, temoignage vecu, ajout expert), a faire poster
  par l'entourage pour amorcer la conversation ;
- Diversite des techniques d'accroche (max 1 "chiffre inattendu" sur 3).

**Post pedagogique (case 3)** : annoncer un nombre clair d'etapes/leviers (3 a 5), detailles dans
l'ordre ou ils apparaitront sur l'infographie. Texte et image doivent se recouper.

---

### Etape 4-bis. Prompts image

**Charger maintenant** : `references/guide-image-prompt.md` (qui lit la charte dans profil.md).

- Posts 1 et 2 (tension, aspiration, emotion) : TYPE 2 Photographie reelle (avec contradiction visuelle qui interpelle).
- Post 3 (pedagogie, methode) : TYPE 1 Ressource manuscrite (cahier / tableau / manuel / collage, ecrit a la main).

Generer le prompt complet avec les couleurs, polices et signature du profil. Conserver la
precision (matieres, lumiere, tailles px, hex, polices).

**Controle de vraisemblance avant livraison (posts 1 et 2 uniquement, TYPE 2).** Une fois les deux
prompts photo ecrits, les relire contre l'etape C de `guide-image-prompt.md` et les corriger sur
place : continuite des objets traversants, ancrage de l'echelle, coherence optique et lumineuse de
l'element paradoxal, lisibilite du geste, honnetete de la scene, survie au recadrage 4:5. Ne livrer
qu'apres correction. **Le prompt TYPE 1 du post 3 n'est PAS soumis a ce controle : le laisser tel quel.**

---

### Etape 5. Affichage en conversation (allege)

Pour chaque post :

```
=======================================
POST 1/3 - [TITRE COURT]
=======================================
ANGLE : [une phrase]
SOURCE : [titre + URL]
---
[POST LINKEDIN]
---
COMMENTAIRE DE SUIVI :
[3-5 phrases]
---
COMMENTAIRES D'AMIS (a faire poster) :
1. [Question naive] : [1-2 phrases]
2. [Temoignage vecu] : [1-2 phrases]
3. [Ajout expert] : [1-2 phrases]
---
CONCEPT VISUEL : [Type] - [Couleur dominante]
IDEE VISUELLE : [2-3 phrases en francais]
```

**Ne PAS afficher le prompt image complet** : il est sauvegarde dans le .docx.

---

### Etape 6. Sauvegarde via le generateur externe

```bash
pip install python-docx --break-system-packages -q 2>/dev/null
mkdir -p /tmp/lk-drafts && rm -f /tmp/lk-drafts/*.json
```

Pour chaque post, ecrire un JSON dans `/tmp/lk-drafts/` :

```json
{
  "date": "YYYY-MM-DD",
  "angle": "...",
  "source_titre": "...",
  "source_url": "https://...",
  "post_texte": "...",
  "commentaire": "...",
  "commentaires_amis": [
    {"angle": "Question naive", "texte": "..."},
    {"angle": "Temoignage vecu", "texte": "..."},
    {"angle": "Ajout expert", "texte": "..."}
  ],
  "concept_visuel": "TYPE 2 - Photographie reelle - Tension",
  "signature": "[domaine du profil, ou chaine vide]",
  "prompt_image": "...prompt complet GPT Image 2.0 (format 4:5, 1080x1350)...",
  "save_path": "./AutomatiserLinkedIn/posts/YYYY-MM-DD-slug.docx"
}
```

Puis, en un seul appel :

```bash
python3 ${CLAUDE_PLUGIN_ROOT:-.}/skills/post-depuis-actu/scripts/generate_post.py /tmp/lk-drafts/*.json
```

Si `${CLAUDE_PLUGIN_ROOT}` n'est pas defini, retrouver le script :
`find / -path "*post-depuis-actu/scripts/generate_post.py" 2>/dev/null | head -1`.

---

### Etape 7. Historique

Ajouter 3 lignes dans `./AutomatiserLinkedIn/posts_recents.md` :
```
| YYYY-MM-DD | slug | [angle] | [type visuel] |
```
Supprimer les entrees de plus de 60 jours.

---

### Etape 8. Presentation

Presenter les 3 .docx via `mcp__cowork__present_files`. Proposer en une phrase : modifier un
angle, changer un visuel, relancer sur un autre theme.
