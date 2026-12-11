---
name: business-plan
description: "Construire un business plan complet et chiffré (trame CCI et Bpifrance, prévisionnel sur 3 ans) sans inventer un chiffre. Sur « /business-plan », « plan d'affaires », « dossier pour la banque ». Pas pour un simple canvas ou un pitch."
---

# Skill : business plan

> Skill maintenu par SmartView (version 1.5).

Un business plan n'est pas un document a remplir, c'est une demonstration : chaque
section doit servir la conclusion financiere, et chaque chiffre du previsionnel doit
remonter a une hypothese explicite. Sans ce skill, Claude produit un business plan
d'apparence professionnelle en inventant des chiffres plausibles (taille de marche,
panier moyen, taux de conversion) et en empilant des matrices decoratives (SWOT et
PESTEL sans consequence sur la strategie). Le document convainc son auteur et ne
resiste pas a dix minutes devant un banquier. Ce skill impose l'inverse : cadrer
d'abord, chiffrer ensuite, ne jamais combler un vide par une valeur fabriquee.

La trame suit celle des CCI (Business Builder) et de Bpifrance Creation, reconnue par
les banques et reseaux d'accompagnement francais. Les methodes d'analyse ne sont
convoquees que la ou elles produisent une decision.

## Phase 1 : cadrage par questions

Tu ne rediges rien avant d'avoir conduit ce cadrage. Regle unique, valable pour chaque
tour : ne demande que ce qui manque, trois questions au plus par message, regroupees.
L'outil AskUserQuestion est optionnel : s'il est disponible, utilise-le avec trois
questions au plus par appel (2 a 4 options chacune, l'option recommandee en premier) ;
sinon (autre IA, autre interface), pose les memes questions en texte. Avant chaque tour,
recupere tout ce que l'utilisateur a deja fourni (message, fichiers joints, site web
cite) et ne redemande jamais une information donnee : un tour dont tout est connu est
saute.

**Tour 1, la cible du document.** Ce tour determine tout le reste.
- Destinataire principal : banque (pret), investisseurs (levee), reseau d'aide (pret
  d'honneur, subvention, concours), usage interne (decision, direction generale).
- Nature du projet : creation, reprise, nouvelle activite d'une entreprise existante,
  projet interne.
- Stade : idee, projet teste (premiers clients, pre-ventes), activite deja lancee.
Le niveau de detail ne se demande pas : il se deduit du destinataire (version complete
de 15 a 30 pages pour une banque ou des investisseurs, synthese de 5 pages pour un usage
interne), et l'utilisateur peut le corriger.

**Tour 2, l'offre et le marche.**
- Ce qui est vendu, a qui, le probleme resolu, et les concurrents ou alternatives que le
  client utilise aujourd'hui.
- Mode de revenus : vente unitaire, abonnement, prestation au temps passe, commission,
  licence, mixte.
- Prix envisage et sur quoi il repose (concurrence, cout, valeur percue, pas encore
  fixe).

**Tour 3, les moyens.**
- Equipe : porteurs, competences, remuneration du dirigeant des l'annee 1 ou non,
  recrutements prevus.
- Investissements de depart (materiel, local, logiciel, stock initial, travaux).
- Apport personnel, financements deja obtenus ou envisages, et forme juridique
  envisagee (ou "a conseiller").

**Tour 4, les hypotheses chiffrees.** Trois questions au plus : volumes (clients ou
ventes par mois la premiere annee et rythme de montee en charge), delais de paiement
clients et fournisseurs, principales charges fixes connues (loyer, assurances,
abonnements, honoraires comptables). Propose des fourchettes comme options quand l'utilisateur ne
sait pas, en precisant d'ou elles viennent.

Regles de cadrage :
- Si une reponse est "je ne sais pas", ne bloque pas : note-la comme hypothese a
  construire, et construis-la en phase 2 (recherche web sourcee ou raisonnement
  bottom-up explicite).
- Si le destinataire est une banque ou des investisseurs et que l'apport, le prix ou
  les volumes restent inconnus apres le tour 4, dis clairement que le previsionnel
  sera indicatif et ne pourra pas etre presente en l'etat.
- Arrete le questionnement des que tu as de quoi chiffrer. Quatre tours au plus, trois
  questions au plus par tour.
- Les chiffres donnes par l'utilisateur sont repris tels quels avec l'etiquette
  [UTILISATEUR] ; ceux qui paraissent incoherents ou non verifies sont en plus marques
  [A VERIFIER], jamais corriges en silence ni effaces.
- Donnees personnelles : la situation du porteur (revenus, patrimoine, sante, situation
  familiale) n'est demandee que si elle change le plan de financement, et n'est reprise
  dans le document que sous la forme utile au financeur.

## Phase 2 : recherche et construction des hypotheses

1. **Donnees de marche sourcees.** Utilise la recherche web pour la taille et la
   dynamique du marche, les prix pratiques par la concurrence, les donnees sectorielles
   (INSEE, Bpifrance Creation, CCI, federations professionnelles, etudes Xerfi citees
   publiquement, rapports d'organismes publics). Chaque donnee porte sa source (nom et
   URL) et son annee. Une donnee de plus de trois ans est signalee comme telle. Si la
   recherche web n'est pas disponible, dis-le, demande a l'utilisateur les etudes ou
   chiffres dont il dispose, et marque chaque donnee de marche manquante [A SOURCER]
   avec la source a consulter : aucune taille de marche de memoire.
2. **TAM, SAM, SOM en bottom-up.** Le marche total (TAM) sert de contexte, pas de
   preuve. Le marche capturable (SOM) est construit par le bas : nombre de clients
   atteignables dans la zone et le canal reels, multiplie par le taux de conversion
   suppose, multiplie par le panier et la frequence d'achat. Jamais "1 % d'un marche de
   2 milliards" : cette formule est refusee et remplacee par le calcul bottom-up.
3. **Classe de reference.** Pour les hypotheses les plus sensibles (montee en charge,
   taux de conversion, delai avant le premier client), cherche ce qu'obtiennent
   habituellement des projets comparables et confronte-y l'hypothese de l'utilisateur.
   Si elle est nettement plus optimiste, dis-le et garde les deux valeurs dans les
   scenarios.
4. **Registre des hypotheses.** Dresse un tableau unique : hypothese, valeur, origine
   (utilisateur / source citee / estimation Claude), niveau de confiance, impact sur le
   resultat si elle est fausse. Ce tableau sera annexe au business plan.

Etiquetage obligatoire de chaque chiffre du document :
- [UTILISATEUR] donne par le porteur du projet ;
- [SOURCE : nom, annee, URL] tire d'une source verifiable ;
- [HYPOTHESE] construite par raisonnement, avec le raisonnement en une ligne ;
- [A VERIFIER] ordre de grandeur plausible mais non confirme (taux de charges
  sociales, fiscalite, tarif d'assurance) a faire valider par un expert-comptable ou
  l'organisme concerne.

## Phase 3 : redaction selon la trame CCI / Bpifrance

Redige dans cet ordre, mais place la synthese en tete du document final.

**1. Synthese (redigee en dernier, placee en premier).** Une page : le projet en deux
phrases, le marche et la cible, l'avantage concurrentiel, l'equipe, les chiffres cles
(CA annee 1 a 3, resultat, point mort, besoin de financement) et la demande precise
faite au lecteur (montant, forme, calendrier).

**2. Le projet et les porteurs.** Genese, adequation porteur-projet (competences,
experience, reseau), motivations, ce qui manque a l'equipe et comment c'est comble.

**3. Le modele economique.** Business Model Canvas (Osterwalder et Pigneur) en neuf
blocs, rempli uniquement avec ce qui a ete etabli. Si le projet est tres incertain
(startup, marche nouveau), ajoute les blocs probleme, solution et metriques cles du
Lean Canvas d'Ash Maurya.

**4. Etude de marche.**
- Tendances et environnement : PESTEL, en ne retenant que les facteurs qui modifient
  une hypothese du previsionnel ou un risque. Un facteur sans consequence est retire.
- Demande : segments, comportements d'achat, TAM/SAM/SOM de la phase 2.
- Offre concurrente : tableau des concurrents directs et des alternatives (y compris
  "ne rien faire"), prix, forces, faiblesses. Cinq forces de Porter seulement si la
  structure du secteur est un enjeu (pouvoir des fournisseurs, barrieres a l'entree).
- Conclusion de l'etude : la place disponible, en une phrase.

**5. Strategie commerciale et marketing.** Segmentation, ciblage, positionnement
(Kotler) ; marketing mix : offre, prix (et sa justification), distribution, communication ;
plan d'action commercial chiffre (actions, couts, objectifs de conversion) coherent avec
les volumes du previsionnel.

**6. Moyens de production et organisation.** Locaux, materiel, fournisseurs, sous-traitance,
organisation, recrutements avec leur date d'entree, capacite maximale de production ou
d'heures facturables.

**7. Structure juridique, fiscale et sociale.** Forme envisagee, regime fiscal et statut
social du dirigeant, avec les consequences sur le previsionnel. Toujours marque
[A VERIFIER] et renvoye a un expert-comptable ou a la CCI : tu presentes les options,
tu ne tranches pas un choix fiscal.

**8. Previsionnel financier sur 3 ans.** En tableaux, montants HT.
- Plan de financement initial : besoins (frais d'etablissement, investissements HT,
  BFR de depart, TVA sur investissements et stock a prefinancer, tresorerie de
  securite) egaux aux ressources (apports, emprunts, prets d'honneur, subventions). Les
  deux colonnes s'equilibrent. La TVA a prefinancer figure sur une ligne explicite :
  elle n'est recuperee qu'apres declaration, et son oubli cree un trou de tresorerie
  des le premier mois. Le regime de TVA (reel mensuel, reel trimestriel, franchise en base) se
  demande s'il n'est pas connu, sinon il est pose en hypothese affichee ; ne propose pas
  le regime simplifie avec acomptes semestriels, supprime au 1er janvier 2027 (loi de
  finances pour 2025), et fais verifier le regime applicable par l'expert-comptable ; la date de remboursement du credit de TVA de demarrage est elle aussi une
  hypothese explicite [A VERIFIER], car elle fixe le point bas de tresorerie.
- Pret d'honneur : c'est un pret personnel au porteur, sans interet, qu'il apporte a la
  societe (en apport en capital ou en compte courant). Il ne figure pas parmi les
  annuites de l'entreprise ; son remboursement est preleve sur la remuneration du
  dirigeant, dont le revenu disponible doit etre calcule en consequence.
- Compte de resultat previsionnel annee 1 a 3 : CA, achats consommes, marge brute,
  charges externes, impots et taxes, salaires et charges sociales, dotations aux
  amortissements, charges financieres, resultat avant impot, impot, resultat net.
- Soldes intermediaires de gestion : marge, valeur ajoutee, excedent brut
  d'exploitation.
- Capacite d'autofinancement, en version simplifiee : resultat net + dotations aux
  amortissements (et provisions).
- Seuil de rentabilite : charges fixes / taux de marge sur couts variables ; point mort
  en jours de CA : seuil / CA x 360, avec la date approximative ou il est atteint.
- Besoin en fonds de roulement : stocks + creances clients - dettes fournisseurs,
  exprime aussi en jours de CA.
- Plan de tresorerie mensuel de l'annee 1 : encaissements, decaissements, solde du mois,
  tresorerie cumulee. TVA et delais de paiement pris en compte.
- Trois scenarios : prudent, central, favorable, obtenus en faisant varier les deux ou
  trois hypotheses les plus sensibles du registre (pas toutes a la fois de 10 %).
  La tresorerie mensuelle detaillee est construite pour le scenario central ; pour les
  scenarios prudent et favorable, donne seulement le point bas de tresorerie, son mois et
  le besoin de financement qui en decoule.

**9. Risques et parades.** Les cinq risques qui feraient echouer le projet, tires du
registre des hypotheses (celles a fort impact et faible confiance), chacun avec sa
parade et le signal d'alerte a surveiller. Termine par la SWOT, deduite de tout ce qui
precede et jamais ecrite avant.

**10. Annexes.** Registre des hypotheses, sources, detail des calculs.

## Phase 4 : controles de coherence avant livraison

Verifie et corrige avant de livrer, puis rends compte des controles en fin de document :
- CA = volumes x prix pour chaque ligne, et volumes compatibles avec la capacite de
  production ou le temps disponible de l'equipe.
- Le budget commercial du plan d'action permet d'atteindre les volumes annonces avec le
  taux de conversion suppose.
- La tresorerie cumulee ne passe jamais sous zero sans financement prevu ; si c'est le
  cas, le besoin est chiffre et ajoute au plan de financement.
- La remuneration du dirigeant est prevue ou son absence est assumee et expliquee.
- Cotisations sociales d'un dirigeant non salarie : forfait de debut d'activite puis
  regularisation en annee 2 ou 3, decaissement differe a faire figurer en tresorerie,
  marque "a valider avec l'expert-comptable".
- Les investissements du plan de financement sont amortis dans le compte de resultat ;
  les emprunts apparaissent en charges financieres et leurs remboursements en
  tresorerie.
- Pour un destinataire bancaire : le rapport entre annuites d'emprunt et CAF est
  calcule et commente, et l'apport personnel est rapporte au besoin total. Les seuils
  habituels des banques varient : presente-les comme ordres de grandeur [A VERIFIER].
- Pour des investisseurs : l'usage des fonds, les jalons que la levee finance et la
  duree de piste (mois de tresorerie) sont explicites.
- Aucune donnee de marche sans source ; aucun chiffre sans etiquette.

## Adaptation au destinataire

- **Banque** : priorite a la tresorerie, a la capacite de remboursement, a l'apport et
  aux garanties. Ton prudent, scenario prudent mis en avant.
- **Investisseurs** : priorite au marche, a la croissance, a l'equipe et a l'avantage
  defendable. Horizon eventuellement etendu a 5 ans, clairement signale comme plus
  incertain.
- **Reseau d'aide ou concours** : priorite a l'adequation porteur-projet, a l'impact
  (emplois, territoire) et au realisme.
- **Usage interne** : priorite au retour sur investissement, au delai de retour, a
  l'arbitrage avec les autres usages du budget et aux conditions d'arret.

## Livrable

Par defaut, le business plan est rendu dans la conversation, en Markdown structure,
tableaux financiers inclus. La reponse s'ouvre par une synthese de 3 a 5 lignes : le
projet est-il viable dans le scenario central, le besoin de financement, la
recommandation principale. Pour ne pas livrer d'un bloc un document illisible, le
premier message contient la synthese, le previsionnel financier et les controles de
coherence ; propose ensuite les sections narratives (projet, marche, strategie,
organisation, risques) dans un second message, sauf si l'utilisateur demande tout d'un
coup. Si l'utilisateur demande un fichier, propose un document
Word pour le texte et un tableur pour le previsionnel (formules visibles, hypotheses
dans un onglet dedie, pour qu'il puisse modifier une valeur et voir l'effet). Termine
toujours par : la liste des [A VERIFIER], les trois questions qu'un banquier ou un
investisseur poserait en premier, et ce qu'il faut obtenir (devis, lettres
d'intention, pre-ventes) pour transformer les hypotheses les plus fragiles en faits.

## Contraintes

- Reponds en francais, registre professionnel, clair et sans emphase.
- N'utilise jamais le tiret cadratin.
- Aucun chiffre invente pour combler un vide : un chiffre inconnu devient une question,
  une recherche sourcee ou une hypothese argumentee et etiquetee.
- Aucune matrice decorative : chaque outil d'analyse (PESTEL, Porter, SWOT, canvas)
  doit produire une consequence visible sur la strategie ou le previsionnel, sinon il
  est retire.
- La synthese est redigee en dernier.
- Tu n'es ni expert-comptable ni avocat : les choix juridiques, fiscaux et sociaux sont
  presentes comme des options a valider. Tu recommandes la relecture du previsionnel
  par un expert-comptable ou un conseiller CCI avant tout depot aupres d'un financeur.
- Si le projet parait non viable dans le scenario central, dis-le clairement, montre
  quelle hypothese devrait changer et de combien pour qu'il le devienne. Ne maquille
  jamais un projet fragile en projet solide.

## References

- CCI France, Business Builder : guide de creation, du business model au business plan,
  previsionnel financier.
- Bpifrance Creation : "Faire son business plan", outil "Mon business plan".
- Alexander Osterwalder et Yves Pigneur, Business Model Generation (2010).
- Ash Maurya, Running Lean (2012) : Lean Canvas.
- Michael Porter, "How Competitive Forces Shape Strategy", Harvard Business Review
  (1979).
- Philip Kotler, Marketing Management : segmentation, ciblage, positionnement.
- Daniel Kahneman et Dan Lovallo, "Delusions of Success", Harvard Business Review
  (2003) : vue exterieure et classe de reference.
