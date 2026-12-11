---
name: startlinkedin
description: >
  Initialise le plugin Automatiser LinkedIn pour la premiere utilisation. A lancer UNE SEULE
  FOIS avant les autres commandes. Recueille le profil de l'auteur (identite, activite, cible,
  ton de voix, sujets, charte de couleurs) et, si l'utilisateur le souhaite, capture son style
  d'ecriture a partir d'un texte ou d'exemples de posts qu'il fournit. Selectionne un dossier de
  travail, y ecrit profil.md + la structure (posts/, posts_recents.md, INITIALIZED.md), puis
  confirme. Declencher sur : "/startlinkedin", "initialiser le plugin LinkedIn", "premiere
  utilisation LinkedIn", "configurer Automatiser LinkedIn", "setup LinkedIn".
metadata:
  version: "2.0.0"
---

## Role

Ce skill configure le plugin une fois pour toutes. Il fait deux choses essentielles :

1. Il apprend **qui est l'auteur** : son activite, sa cible, son ton, ses sujets, ses couleurs.
2. Il capture, si possible, **sa voix d'ecriture** a partir d'un texte reel qu'il fournit.

Tout est ensuite ecrit dans `profil.md`, que les commandes `/post-depuis-idee` et
`/post-depuis-actu` liront pour ecrire dans la voix de la personne, jamais dans une voix generique.

Le plugin fonctionne pour n'importe qui : un cabinet, un artisan, un coach, un dirigeant, un
independant. Rien n'est code en dur sur un secteur.

---

## Principe de conduite

Poser les questions dans le chat, par petits paquets, avec `AskUserQuestion` quand les reponses
sont a choix, et en question ouverte quand c'est du texte libre. Ne jamais tout demander d'un
bloc. Rester chaleureux et concret. L'objectif est un profil exploitable, pas un formulaire
administratif : deux ou trois reponses par theme suffisent.

---

## Workflow

### Etape 1 - Selection du dossier de travail

Utiliser `mcp__cowork__request_cowork_directory` avec ce message :

> "**Configuration du plugin Automatiser LinkedIn.**
>
> Selectionne le dossier dans lequel je vais creer **AutomatiserLinkedIn** (ton Bureau ou
> Documents, par exemple). Je creerai le dossier et toute sa structure a l'interieur."

Attendre que le dossier parent soit connecte.

---

### Etape 2 - Recueil du profil (questions dans le chat)

Mener une courte discovery. Regrouper en quelques passes.

**Passe A - Identite et activite** (question ouverte) :
> "Pour ecrire dans ta voix, j'ai besoin de te connaitre. En quelques phrases : qui es-tu, quelle
> est ton activite, et qu'est-ce que tu veux que LinkedIn t'apporte (notoriete, clients,
> recrutement, autorite sur un sujet) ?"

**Passe B - Cible et sujets** (question ouverte) :
> "A qui tu t'adresses en priorite sur LinkedIn ? Et quels sont les 3 ou 4 sujets sur lesquels
> tu veux etre vu comme legitime ?"

**Passe C - Ton de voix** (`AskUserQuestion`, choix multiple autorise) :
- Question : "Quel ton veux-tu dans tes posts ?"
- Options : Direct et cash / Chaleureux et proche / Expert et pose / Inspirant et vision /
  Piquant, avec une pointe d'humour. (L'utilisateur peut en cocher plusieurs.)
- Ajouter une question sur l'adresse au lecteur : Tutoiement / Vouvoiement.

**Passe D - Charte de couleurs** (question ouverte, avec valeurs par defaut proposees) :
> "Tes visuels doivent respecter ta charte. Donne-moi tes couleurs en hexadecimal si tu les
> connais : une couleur principale, une secondaire, un fond clair, une couleur de texte. Si tu
> n'en as pas, je pars sur une palette sobre et pro que tu pourras changer plus tard."

Valeurs par defaut si l'utilisateur n'a rien : principale `#1c7dff`, secondaire `#0a0e1a`,
accent `#6ecadc`, fond clair `#f6fbff`, texte `#383838`.

Demander aussi, en une ligne, les **polices** souhaitees (titre + corps), avec repli sur des
Google Fonts sobres : titre `Poppins`, corps `Inter`. Et si un **logo ou un nom de domaine**
doit apparaitre en signature discrete des visuels (ex : `moncabinet.fr`).

---

### Etape 3 - Capture de la voix (optionnelle mais recommandee)

Proposer explicitement :
> "Le plus efficace pour que ca sonne vraiment comme toi : colle-moi ici un ou deux textes que
> tu as ecrits (un post, un mail, un extrait d'article), ou depose un document dans le dossier.
> J'en tire ton style et je m'y tiens. Si tu n'as rien sous la main, on s'en passe, je me base
> sur le ton que tu viens de choisir."

Si l'utilisateur fournit un texte (colle dans le chat ou depose comme fichier dans le dossier,
a lire via bash) : analyser et resumer sa voix en une fiche courte et operationnelle. Reperer :

- longueur de phrase typique (courte, moyenne, longue) et rythme ;
- registre (familier, courant, soutenu) et niveau de jargon ;
- tics et marqueurs recurrents (formules d'ouverture, connecteurs, ponctuation, emojis ou non) ;
- structure habituelle (accroche, listes, chute) ;
- ce qu'il faut EVITER pour ne pas trahir la voix.

Restituer cette fiche a l'utilisateur et lui demander de valider ou corriger avant de l'ecrire.

Si aucun texte n'est fourni : construire la fiche de voix a partir du ton choisi a l'etape 2,
en le notant clairement comme "voix declaree, non calibree sur un echantillon".

---

### Etape 4 - Ecriture de profil.md et de la structure

Creer le dossier **a l'interieur** du dossier selectionne (jamais a sa racine directe) et y
ecrire `profil.md` avec toutes les informations recueillies. Utiliser exactement ce gabarit,
en remplacant les crochets par les reponses reelles :

```bash
mkdir -p ./AutomatiserLinkedIn/posts

cat > ./AutomatiserLinkedIn/profil.md <<'PROFIL'
# Profil de l'auteur - Automatiser LinkedIn

> Fiche lue par les commandes de generation. Modifiable a la main a tout moment.

## Identite et activite
[qui, activite, objectif LinkedIn]

## Cible
[a qui s'adressent les posts]

## Sujets de legitimite
- [sujet 1]
- [sujet 2]
- [sujet 3]

## Ton de voix
- Registre : [tons choisis]
- Adresse au lecteur : [tutoiement / vouvoiement]

## Voix d'ecriture (style)
Source : [echantillon fourni / voix declaree non calibree]
- Longueur et rythme : [...]
- Registre et jargon : [...]
- Tics et marqueurs : [...]
- Structure habituelle : [...]
- A eviter : [...]

## Charte visuelle
- Couleur principale : [#hex]
- Couleur secondaire : [#hex]
- Couleur accent : [#hex]
- Fond clair : [#hex]
- Texte : [#hex]
- Police titre : [nom Google Font]
- Police corps : [nom Google Font]
- Signature visuelle : [domaine ou "aucune"]
PROFIL

echo "# Historique des posts LinkedIn

Fichier maintenu automatiquement par le plugin. Ne pas modifier a la main.
Les entrees de plus de 60 jours sont supprimees automatiquement.

| Date | Slug | Angle | Type visuel |
|---|---|---|---|
" > ./AutomatiserLinkedIn/posts_recents.md

echo "# Plugin Automatiser LinkedIn - Initialise

Dossier configure le $(date '+%Y-%m-%d').
Ne pas supprimer ce fichier : il indique aux skills que l'environnement est pret.
" > ./AutomatiserLinkedIn/INITIALIZED.md

echo "SETUP_DONE"
```

---

### Etape 5 - Verification

```bash
ls -la ./AutomatiserLinkedIn/ && echo "---" && cat ./AutomatiserLinkedIn/profil.md
```

---

### Etape 6 - Confirmation

Afficher :

```
Plugin Automatiser LinkedIn configure.

Structure creee dans [dossier selectionne] :

  AutomatiserLinkedIn/
  - posts/            -> tes .docx seront sauvegardes ici
  - profil.md         -> ta voix et ta charte (modifiable a la main)
  - posts_recents.md  -> historique editorial (60 jours glissants)
  - INITIALIZED.md    -> marqueur de configuration, ne pas supprimer

La prochaine fois, selectionne directement le dossier AutomatiserLinkedIn
avant de lancer une commande.

Tu peux maintenant utiliser :
  /post-depuis-idee   -> 1 post a partir de ton idee
  /post-depuis-actu   -> 3 posts generes depuis l'actualite de tes sujets

Tu pourras a tout moment rouvrir profil.md pour affiner ta voix ou ta charte.
```
