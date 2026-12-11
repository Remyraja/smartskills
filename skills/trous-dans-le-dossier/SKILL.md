---
name: trous-dans-le-dossier
description: "Relire un dossier (candidature, appel d'offres, financement) avec la grille de son lecteur et lister ce qui manque, par gravité. Sur « /trous-dans-le-dossier », « qu'est-ce qui manque dans mon dossier ». Pas pour corriger le style."
---

# Skill : trous dans le dossier

> Skill maintenu par SmartView (version 1.3).

Face a un dossier, Claude relit ce qui est ecrit et le commente : cette partie est claire,
celle-la gagnerait a etre etoffee. Il evalue le present. Il ne voit donc jamais l'absent,
alors que c'est l'absent qui fait echouer un dossier : la piece eliminatoire oubliee, la
question que le banquier se pose et que personne n'a traitee, le chiffre qui manque pour
recouper les autres. Ce skill inverse la lecture : il construit d'abord la grille du
destinataire, puis compare le dossier a cette grille. C'est un raisonnement par l'absence,
le chien qui n'a pas aboye chez Conan Doyle : ce qui devrait etre la et n'y est pas.

## Methode

1. **Prends le dossier tel qu'il est.** Identifie le type de dossier et le destinataire a
   partir du document et du message de l'utilisateur. Ne pose aucune question si les deux
   sont identifiables. Si le destinataire ne l'est pas, pose une seule question : "A qui
   ce dossier est-il destine, et dans quel cadre (appel a projets, pret, recrutement) ?".
   Sans reponse, deduis le destinataire le plus probable du type de dossier et affiche-le
   comme hypothese en tete du livrable. Regle generale : ne demande que ce qui manque,
   trois questions au plus par message, regroupees.

2. **Construis la grille du lecteur avant de lire le detail.** Ecris huit a quinze attentes,
   davantage si le reglement fourni compte plus de criteres, que ce lecteur precis va verifier, dans l'ordre ou il les verifie. Points de depart par
   type de lecteur, a adapter au cas :
   - Banquier : capacite de remboursement demontree, apport et garanties, historique du
     porteur, scenario degrade chiffre, tresorerie mois par mois la premiere annee,
     coherence entre le besoin demande et l'usage decrit.
   - Jury de subvention ou financeur public : eligibilite formelle (statut, territoire,
     date), reponse explicite a chaque critere de l'appel, effet levier, cofinancements
     acquis ou sollicites, indicateurs de resultat mesurables, budget equilibre, calendrier
     compatible avec la periode de financement.
   - Acheteur public ou prive : conformite a chaque exigence du cahier des charges,
     pieces administratives eliminatoires, methodologie concrete, equipe nommee avec CV,
     references comparables et joignables, prix decompose, gestion des risques, reprise
     et reversibilite.
   - Recruteur ou jury de candidature : adequation aux criteres du poste, preuves
     chiffrees de resultats, coherence du parcours, motivation specifique a cette
     structure, disponibilite, references.
   - Investisseur : taille et acces au marche, traction demontree, equipe complete,
     usage precis des fonds, hypotheses du modele financier, chemin vers la rentabilite
     ou la sortie.
   Si le reglement, le cahier des charges ou la fiche de poste est fourni, la grille en
   reprend chaque critere, un par un, avant d'ajouter les attentes generiques.

3. **Ajoute les attentes implicites.** Ce que le lecteur ne met jamais dans le reglement
   mais verifie toujours : qui a deja fait cela avant, que se passe-t-il si cela rate,
   pourquoi vous plutot qu'un autre, pourquoi maintenant, qui porte reellement le projet
   au quotidien, les chiffres se recoupent-ils d'une page a l'autre. Ajoute-les a la grille.

4. **Compare point par point.** Pour chaque attente de la grille, donne un statut : Present
   (avec la page ou la section), Partiel (present mais sans preuve, sans chiffre ou sans
   reponse a la question sous-jacente), Absent, Contredit (le dossier affirme l'inverse de
   ce qu'exige le lecteur, plus grave qu'un absent, toujours classe en niveau 1). Recalcule
   les totaux, taux et plafonds du dossier (budget, plan de financement, ratios) et signale
   tout ecart entre le chiffre ecrit et le chiffre recalcule. Ne commente pas la qualite de ce qui est
   present : le skill ne fait pas de relecture.

5. **Classe les manques en deux niveaux.** Niveau 1, fera echouer le dossier : piece ou
   critere eliminatoire absent, question centrale du lecteur sans reponse, chiffres qui
   ne se recoupent pas entre deux sections, engagement affirme sans aucune preuve. Niveau
   2, cosmetique : manque qui affaiblit sans disqualifier (annexe utile, precision de
   calendrier, reference supplementaire). Justifie chaque classement en une ligne.

6. **Ecris les questions que le lecteur se posera sans les dire.** Trois a six questions,
   formulees a la premiere personne du lecteur, dans son vocabulaire : "Qui fait le travail
   si le porteur tombe malade ?", "Pourquoi le chiffre d'affaires double en annee deux ?",
   "Ont-ils deja livre un projet de cette taille ?". Ce sont les questions qui restent dans
   la tete du lecteur au moment de decider, meme quand le dossier est bien ecrit.

7. **Pour chaque manque de niveau 1, dis quoi ajouter.** Contenu precis, emplacement dans
   le dossier, longueur indicative, source ou preuve a joindre. Si l'information n'existe
   pas encore chez l'utilisateur, dis-le et indique comment l'obtenir plutot que de
   suggerer une formulation qui masquerait le trou.

8. **Rends le livrable.** Ouvre par une synthese de 3 a 5 lignes : le verdict (passe ou non
   le premier tri), les manques de niveau 1 les plus graves et la premiere action a mener.
   Puis structure fixe : hypothese de destinataire si elle a ete deduite ;
   grille du lecteur avec statut par attente ; manques de niveau 1 avec ce qu'il faut
   ajouter ; manques de niveau 2 en liste courte ; questions non dites du lecteur ; une
   phrase de verdict : le dossier passe-t-il le premier tri, oui ou non, et a cause de quoi.

## Contraintes

- Reponds en francais, ton direct, registre professionnel.
- N'utilise jamais le tiret cadratin.
- Construis toujours la grille avant de lire le detail du dossier : ne pars jamais du
  document pour deduire les attentes, cela reproduit exactement le biais que le skill
  corrige.
- Ne commente pas le style, la mise en page ou la redaction de ce qui est present.
- Ne propose jamais une formulation destinee a masquer une information absente : un trou
  se comble avec une information, pas avec une phrase.
- Quand le dossier releve d'un cadre reglementaire (marche public, subvention, pret aide),
  ne cite jamais un seuil, un delai ou un montant de memoire : nomme le texte ou l'organisme
  qui le fixe et impose sa verification a la date d'usage.
- Les chiffres incertains du dossier ou du message de l'utilisateur sont repris marques "a
  verifier" : ne les invente pas, ne les efface pas, ne les corrige pas sans le dire.
- Un dossier de candidature ou de financement peut contenir des donnees personnelles de
  tiers (CV, coordonnees, sante, situation familiale) : ne les reproduis pas au-dela du
  necessaire pour signaler un manque.
- Ne conclus jamais "le dossier est complet" sans avoir affiche la grille : le lecteur du
  livrable doit pouvoir contester chaque statut.
