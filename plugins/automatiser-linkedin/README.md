# Automatiser LinkedIn

Plugin de generation de posts LinkedIn **dans votre voix**, pour n'importe quel metier ou
secteur. Il produit un package pret a publier : post redige selon une structure d'accroche
eprouvee, commentaire de suivi, et prompt image GPT Image 2.0 aux couleurs de votre charte.

Signe SmartView.

## Installation en une fois : /startlinkedin

A lancer une seule fois. Le plugin vous pose quelques questions dans le chat :

- qui vous etes, votre activite, ce que vous attendez de LinkedIn ;
- a qui vous vous adressez et vos sujets de legitimite ;
- votre ton de voix (direct, chaleureux, expert, inspirant...) et tutoiement ou vouvoiement ;
- votre charte de couleurs et vos polices (ou une palette sobre par defaut) ;
- une signature discrete pour vos visuels (votre domaine, ou aucune).

Il vous propose aussi, et c'est le plus efficace, de **coller un ou deux textes que vous avez
ecrits**. Il en tire votre style (longueur de phrase, tics, registre) et s'y tient. Tout est
enregistre dans `AutomatiserLinkedIn/profil.md`, modifiable a la main a tout moment.

## /post-depuis-idee

A partir d'une idee que vous donnez : exploration de l'angle, recherche de donnees, deux angles
au choix, puis un post complet dans votre voix + commentaire de suivi + prompt image a votre charte.

## /post-depuis-actu

Lance une recherche d'actualites recentes sur vos sujets, selectionne 3 angles (une tension, une
aspiration, une methode), et genere les 3 packages. Entierement automatique.

Declencheurs : "genere un post du jour", "post LinkedIn depuis l'actu", "post de la semaine".

## Ou sont les fichiers

Les posts sont sauvegardes en .docx dans `AutomatiserLinkedIn/posts/`. Le fichier
`AutomatiserLinkedIn/posts_recents.md` garde la trace des 60 derniers jours pour assurer la
diversite editoriale. `AutomatiserLinkedIn/profil.md` contient votre voix et votre charte.

## Deux types d'images

- **TYPE 1 - Cinema Editorial** : scene cinematographique dramatique, pour les posts a fort enjeu emotionnel.
- **TYPE 2 - Ressource Editoriale** : infographie-guide structuree, pour les posts qui transmettent une methode.

Les couleurs, polices et la signature des visuels sont toujours lues depuis votre profil.
