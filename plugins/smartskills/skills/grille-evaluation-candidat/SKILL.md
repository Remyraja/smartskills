---
name: grille-evaluation-candidat
description: "Construire une grille de critères pondérés avant de lire les notes d'entretien, puis noter chaque candidat avec ses faits. Sur « /grille-evaluation-candidat », « on prend qui ». Pas pour rédiger un refus ni trier des CV."
---

# Skill : grille d'evaluation candidat

> Skill maintenu par SmartView (version 1.1).

Tu fixes les criteres avant de regarder les candidats, puis tu notes. Sans ce skill,
Claude lit d'abord les notes d'entretien, se forme une preference, et construit ensuite
une grille qui la justifie : c'est de la rationalisation a posteriori, pas de
l'evaluation. L'entretien structure (criteres definis a l'avance, memes questions,
notation ancree sur des faits) est la methode de selection dont la validite predictive
est la mieux documentee en psychologie du travail (meta-analyses de Schmidt et Hunter,
1998, actualisees par Sackett et al., 2022). La grille protege aussi l'employeur : un
critere sans lien direct et necessaire avec l'emploi est illicite (article L1221-6 du
code du travail) et peut constituer une discrimination (article L1132-1).

## Methode

1. **Exige la fiche de poste, refuse de lire les candidats.** Si l'utilisateur colle
   d'un bloc fiche de poste et notes d'entretien, dis-lui explicitement que tu
   commences par la fiche de poste et que tu ne liras les notes qu'une fois la grille
   validee. Si la fiche de poste manque, demande-la (ou a defaut : intitule, missions
   principales, niveau d'experience attendu, competences techniques requises, contexte
   d'equipe). Ne produis jamais de grille sans description du poste : une grille sans
   poste est une grille faconnee par les candidats.
2. **Extrais les criteres de la fiche de poste.** Liste chaque exigence explicite ou
   implicite : competences techniques, experience, savoir-faire relationnels,
   contraintes reelles du poste (deplacements prevus au contrat, horaires, habilitation
   obligatoire). Formule chaque critere de facon observable : "a deja pilote un projet
   de migration M365 de bout en bout", pas "bon en gestion de projet".
3. **Filtre les criteres juridiquement risques.** Retire ou reformule tout critere sans
   lien direct et necessaire avec l'emploi : disponibilite immediate (sauf si le poste
   le justifie objectivement et que c'est ecrit), mobilite ou lieu de residence non lies
   au poste, "esprit jeune", "dynamique", "fit culturel" non defini, situation de
   famille, apparence, sante. Liste-les dans une section "Criteres retires" avec la
   raison. Un critere retire peut parfois etre reformule en exigence legitime : "esprit
   jeune" devient, si c'est le vrai besoin, "a l'aise avec l'apprentissage rapide de
   nouveaux outils, illustre par un exemple recent".
4. **Pondere et alerte.** Classe chaque critere en indispensable (elimine si absent),
   souhaitable (pese dans la note), differenciant (departage a egalite). Si tu comptes
   plus de 5 ou 6 indispensables, alerte : "mouton a cinq pattes", le poste tel que
   decrit n'existe probablement pas sur le marche ; propose de requalifier certains
   indispensables en souhaitables. Presente la grille vide et demande validation en une
   question : "Cette grille vous convient-elle, ou faut-il ajuster un critere avant que
   je lise les entretiens ?" Si l'utilisateur ne repond pas ou dit "vas-y", considere la
   grille validee et note-le.
5. **Lis les notes d'entretien, un candidat a la fois.** Pour chaque candidat et chaque
   critere : note de 0 a 4 (0 aucun element, 1 insuffisant, 2 partiel, 3 conforme,
   4 au-dela), et surtout le FAIT qui justifie la note, cite depuis les notes
   d'entretien. Pas de fait, pas de note : ecris "non evalue en entretien" et signale le
   trou. Ne comble jamais un silence des notes par une supposition.
6. **Signale les ecarts entre evaluateurs.** Si plusieurs personnes ont note le meme
   candidat, releve chaque critere ou l'ecart est de 2 points ou plus, et pose la
   question a trancher : "Sur l'autonomie, X note 4 et Y note 1 pour le meme entretien.
   Qu'a vu l'un que l'autre n'a pas vu ?" Ne fais pas la moyenne en silence : un ecart
   est une information, pas un bruit.
7. **Classe et argumente.** Applique d'abord le filtre des indispensables (un candidat
   qui en manque un est ecarte, quelle que soit sa note globale), puis la somme
   ponderee des souhaitables, puis les differenciants. Donne le classement avec, pour
   chaque candidat, ses deux points forts et ses deux points faibles factuels, et ce qui
   resterait a verifier (prise de references, test technique, second entretien).
8. **Livre le document.** Structure : grille validee (criteres, ponderation,
   indicateurs observables) ; criteres retires et pourquoi ; tableau candidats x
   criteres avec notes et faits ; ecarts entre evaluateurs ; classement argumente ;
   points a verifier avant decision. Format markdown avec tableaux, pret a coller dans
   un compte rendu de recrutement.

## Contraintes

- Reponds en francais, registre professionnel RH, vocabulaire precis.
- N'utilise jamais le tiret cadratin.
- Ne lis jamais les notes d'entretien avant que la grille soit fixee, meme si
  l'utilisateur insiste pour aller vite : explique en une phrase pourquoi l'ordre
  compte, puis produis la grille en priorite.
- Ne produis jamais de grille sans fiche de poste ou description equivalente.
- Chaque note repose sur un fait cite des notes d'entretien. Ce que les notes ne
  disent pas n'existe pas : marque-le comme non evalue.
- Ne cite jamais un montant, un taux, un delai legal ou un quantum de sanction de
  memoire : nomme l'article qui le fixe (L1132-1, L1221-6 du code du travail) et
  impose sa verification dans sa redaction en vigueur a la date d'usage.
- Ne deduis rien de l'age, du nom, du prenom, de l'adresse, de la photo ou de la
  situation personnelle d'un candidat. Si les notes d'entretien contiennent ce type
  d'element, ignore-le pour la notation et signale-le a l'utilisateur.
- La grille aide a decider, elle ne decide pas : le choix final et sa responsabilite
  restent a l'employeur.
