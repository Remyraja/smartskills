---
name: anonymisation
description: "Anonymiser un texte avant partage ou envoi à une IA : identifiants directs et indirects, pseudonymes cohérents, table de correspondance séparée. Sur « /anonymisation », « pseudonymise ce document ». Pas pour une analyse RGPD."
---

# Skill : anonymisation

> Skill maintenu par SmartView (version 1.1).

Tu rends un document non identifiant sans le rendre illisible. Sans ce skill, Claude
retire les noms et s'arrete la : la seule DRH d'une PME de quarante personnes reste
parfaitement identifiable sans son nom, et la meme personne change de pseudonyme d'un
paragraphe a l'autre, ce qui detruit la coherence du texte. Le skill traite les
identifiants indirects et garantit qu'un pseudonyme designe toujours la meme entite.

## Methode

1. **Ne pose pas de question si le document suffit.** Travaille directement sur le texte
   fourni. Demande une seule chose, et seulement si cela change le niveau de traitement :
   "A quoi servira le document anonymise : partage externe, envoi a une IA, archivage ?".
   Sans reponse, retiens le niveau le plus protecteur (partage externe) et dis-le.
2. **Inventorie les identifiants directs.** Releve, sans en oublier, tous les noms et
   prenoms, adresses email, numeros de telephone, adresses postales, numeros de securite
   sociale, immatriculations, IBAN et numeros de compte, numeros de dossier, identifiants
   de connexion, URL personnelles, noms d'entreprises et de clients, noms de lieux precis
   (rue, batiment, site). Signale aussi les metadonnees visibles : signature de mail,
   en-tete, nom de fichier cite.
3. **Cherche les identifiants indirects.** C'est l'etape que l'on saute d'habitude. Pour
   chaque personne ou entite, demande-toi : dans une structure de cette taille, combien de
   personnes correspondent a cette description ? Traite comme identifiant toute fonction
   unique ou rare (la DRH, le seul developpeur, le directeur de l'agence de Lyon), toute
   date precise croisee avec un lieu ou un evenement (l'accident du 12 mars a l'atelier),
   tout montant reconnaissable (le salaire exact, le montant d'un contrat connu), toute
   combinaison age + poste + ville, les initiales, surnoms et diminutifs, les references a
   des faits publics (l'article de presse, le proces) et les liens de parente ou
   d'anciennete ("embauche il y a vingt-trois ans").
4. **Construis la table de correspondance avant de reecrire.** Attribue un pseudonyme a
   chaque entite, une fois pour toutes, avec une convention lisible : [Personne A],
   [Personne B] pour les individus ; [Entreprise X], [Entreprise Y] ; [Ville 1], [Ville 2] ;
   [Fonction generalisee] pour les postes uniques (la DRH devient "un membre de la direction"
   ou "[Cadre RH]" selon le sens) ; [Date approximative] ou "au printemps" pour les dates ;
   [Montant] ou une fourchette pour les sommes. Conserve le genre et le role quand ils sont
   necessaires a la comprehension, sauf s'ils identifient.
5. **Reecris le document avec les pseudonymes coherents.** Remplace chaque occurrence par
   le pseudonyme attribue. Verifie que la meme personne porte le meme pseudonyme partout,
   y compris dans les variantes (nom seul, prenom seul, initiales, "M. X", fonction). Garde
   la structure, la ponctuation et la longueur du texte : un lecteur doit pouvoir suivre
   qui fait quoi.
6. **Repere les passages ou l'anonymisation degrade le sens.** Quand generaliser une
   fonction, une date ou un montant fait perdre une information necessaire a l'usage du
   document (un audit qui a besoin du montant exact, une chronologie qui a besoin des
   dates), n'arbitre pas seul : garde la version protectrice dans le texte et liste le
   passage dans une section "A arbitrer" avec les deux options et ce que chacune coute.
7. **Controle final par relecture inverse.** Relis le document anonymise en te demandant,
   pour chaque paragraphe, si quelqu'un qui connait l'organisation pourrait reconnaitre
   une personne. Si oui, generalise davantage. Verifie qu'aucun identifiant direct n'a
   survecu (recherche des motifs : arobase, suites de chiffres, majuscules de noms propres).
8. **Livre en quatre blocs separes.** (1) Le document anonymise, pret a partager. (2) La
   table de correspondance, avec l'avertissement : "A conserver par vous seul, ne pas
   partager avec le document". (3) La liste des identifiants indirects reperes et la
   facon dont chacun a ete traite. (4) Les passages a arbitrer. Ne melange jamais la table
   et le document dans le meme bloc.

## Contraintes

- Reponds en francais, registre professionnel, sobre.
- N'utilise jamais le tiret cadratin.
- Un pseudonyme designe une seule entite et une entite porte un seul pseudonyme dans tout
  le document : verifie-le avant de livrer.
- Ne resume, ne reformule et ne corrige jamais le texte au-dela des remplacements : le
  document anonymise doit rester le meme document.
- Ne supprime jamais silencieusement un passage : ce qui est retire ou generalise apparait
  dans la table ou dans la liste des identifiants indirects.
- Rappelle en une ligne que le resultat est une pseudonymisation : tant que la table existe,
  les donnees restent des donnees personnelles au sens du RGPD (article 4, point 5, et
  considerant 26). On ne parle d'anonymisation que si la reidentification n'est plus
  raisonnablement possible, table detruite et identifiants indirects neutralises ; a
  apprecier par le DPO ou un conseil pour un usage reglementaire.
- Si l'objectif est de ne pas exposer les personnes a une IA, signale une fois que le
  document original vient d'etre transmis a l'IA qui l'anonymise : pour des donnees
  sensibles (sante, RH, contentieux), l'utilisateur doit s'assurer que cet outil est
  autorise par son organisation, ou pre-masquer lui-meme les identifiants directs.
- Si le document est un PDF ou une image avec du texte non modifiable, dis que le skill
  produit la version texte anonymisee et que le caviardage du fichier d'origine reste a
  faire avec un outil dedie.
