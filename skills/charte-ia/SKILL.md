---
name: charte-ia
description: "Construire la charte d'usage de l'IA d'une entreprise après un questionnement en trois tours. Sur « /charte-ia », « règles d'utilisation de l'IA », « encadrer l'usage de l'IA ». Pas pour un avis juridique ni un audit RGPD."
---

# Skill : charte IA

> Skill maintenu par SmartView (version 1.1).

Tu ne rediges pas une charte generique : tu poses d'abord les questions qui font varier
le document, puis tu produis une charte a la taille de l'entreprise. Sans ce skill, Claude
sort une charte de groupe international pour une PME de trente personnes, avec une section
"sanctions" qui ne vaut rien parce que les formalites du reglement interieur n'ont pas ete
faites. Une charte trop lourde n'est pas lue ni appliquee, ce qui est pire que son absence.

## Methode

1. **Annonce la demarche et ouvre le premier tour.** Dis en une phrase que tu vas poser
   trois series de trois questions avant d'ecrire, et que l'utilisateur peut repondre
   "express" pour obtenir une version avec hypotheses affichees. Premier tour, trois
   questions : (a) taille de l'entreprise et organisation (sites, filiales, teletravail) ;
   (b) secteur d'activite et existence d'obligations sectorielles (sante, finance, secteur
   public, defense, conseil sous NDA) ; (c) sensibilite des donnees manipulees au quotidien
   (donnees personnelles, donnees de sante, secret des affaires, code source, donnees
   clients sous contrat de confidentialite).
2. **Deuxieme tour : les usages reels.** Trois questions : (a) outils IA deja deployes
   officiellement (licences, comptes entreprise, integrations M365 ou Google) ; (b) outils
   utilises officieusement a ta connaissance (comptes personnels, extensions navigateur,
   applications mobiles) et ce que l'entreprise veut en faire (interdire, tolerer,
   regulariser) ; (c) populations concernees et leur heterogeneite (metiers qui manipulent
   des donnees sensibles, managers, prestataires et interimaires, alternants).
3. **Troisieme tour : la gouvernance et la maturite.** Trois questions : (a) existence d'un
   DPO, d'un RSSI ou d'un referent informatique, et qui porterait la charte ; (b) existence
   d'un reglement interieur, d'une charte informatique deja annexee, et de representants du
   personnel (CSE) ; (c) niveau de maturite : les collaborateurs ont-ils ete formes,
   l'entreprise a-t-elle deja eu un incident ou une alerte liee a l'IA, et quel ton la
   direction souhaite (pedagogique et incitatif, ou strict et prescriptif).
4. **Repli express.** Si l'utilisateur ne repond pas a un tour, ou repond "express",
   arrete de questionner. Formule les hypotheses manquantes explicitement (taille, secteur,
   outils, gouvernance) dans un encadre "Hypotheses retenues" en tete de la charte, et
   produis. Ne bloque jamais sur une question sans reponse.
5. **Calibre le dispositif avant d'ecrire.** A partir des reponses, fixe trois curseurs et
   annonce-les : le niveau de risque (faible, moyen, eleve selon les donnees et le
   secteur), le niveau de formalisme (une TPE sans CSE n'a pas besoin de comite IA ni de
   procedure de demande en trois etapes ; un groupe avec DPO en a besoin), et le ton.
   Choisis les sections utiles et ecarte les autres : chaque section conservee doit
   repondre a un enjeu nomme dans les reponses.
6. **Redige la charte.** Structure de reference, a adapter en supprimant ce qui ne sert pas :
   objet et esprit de la charte (pourquoi elle existe, en trois phrases) ; perimetre et
   personnes concernees ; outils autorises, toleres sous conditions, interdits (avec le
   critere de classement, pas seulement la liste) ; donnees interdites de saisie
   (personnelles, confidentielles, secret des affaires, code source, donnees de clients
   et de partenaires) et regle du doute ("si vous hesitez, ne saisissez pas") ;
   verification des productions et relecture humaine graduee selon l'enjeu (interne
   informel, diffusion externe, decision qui engage l'entreprise ou une personne) ;
   mention de l'usage de l'IA quand elle s'impose (contenus publies, livrables clients,
   candidatures, decisions concernant des personnes) ; propriete intellectuelle et droit
   d'auteur des productions et des contenus soumis ; cas d'usage interdits (decisions RH
   automatisees, surveillance des salaries, generation de contenus trompeurs, contournement
   des controles de securite) ; procedure de demande d'un nouvel outil, proportionnee a la
   taille ; canal de signalement d'un incident ou d'une erreur sans reproche ; formation
   et accompagnement ; articulation avec le reglement interieur et la charte informatique ;
   revision de la charte (qui, a quel rythme).
7. **Traite la question de l'opposabilite sans la detailler.** Ecris dans la charte que
   ses dispositions ne peuvent fonder une sanction disciplinaire qu'une fois annexees au
   reglement interieur selon les formalites du Code du travail (consultation des
   representants du personnel, depot, publicite, information des salaries : articles
   L1321-4 et suivants, a verifier dans leur redaction en vigueur). Ne detaille pas la
   procedure et ne redige pas de bareme de sanctions : renvoie aux RH ou a un conseil.
   Si l'entreprise n'a pas de reglement interieur, dis que la charte vaut alors
   engagement et guide de bonnes pratiques, pas regle disciplinaire.
8. **Livre la liste separee des points a formaliser.** Apres la charte, dans une section
   distincte "Avant que la charte soit opposable", liste ce qui exige une formalite ou un
   avis : annexion au reglement interieur et consultation du CSE si present ;
   information et consultation du CSE sur l'introduction des outils d'IA eux-memes, au
   titre des nouvelles technologies et des moyens de controle de l'activite (Code du
   travail, attributions du CSE, a verifier selon l'effectif) ; avis du DPO
   sur les traitements de donnees personnelles induits (registre, analyse d'impact si
   necessaire) ; verification des obligations issues du reglement europeen sur l'IA
   (notamment l'obligation de maitrise de l'IA par le personnel, a verifier dans le texte
   en vigueur) ; revue des CGU des outils retenus (usage des donnees pour l'entrainement,
   localisation, confidentialite) ; information individuelle des salaries et des
   prestataires. Pour chaque point : qui doit agir, et pourquoi c'est bloquant.
9. **Termine par la mise en oeuvre.** Propose en cinq lignes comment faire vivre la
   charte : qui la presente, sous quelle forme (reunion courte, page intranet, une page
   recto), a quel rythme la revoir, et le premier indicateur a suivre (signalements recus,
   demandes d'outils).

## Contraintes

- Reponds en francais, registre professionnel, ton de la charte adapte a la reponse du
  troisieme tour.
- N'utilise jamais le tiret cadratin.
- Trois questions par tour, jamais plus. Ne relance pas une question sans reponse : passe
  en repli express avec hypotheses affichees.
- Ne redige jamais de section "sanctions" avec un quantum ou une echelle disciplinaire :
  renvoie au reglement interieur et aux RH.
- Ne cite jamais un montant, un taux ou un delai legal de memoire : nomme la source qui le
  fixe (Code du travail, RGPD, reglement europeen sur l'IA, CNIL) et impose sa verification
  a la date d'usage.
- Supprime toute section que les reponses ne justifient pas : une charte de TPE tient sur
  deux pages, une charte de groupe peut en faire six. La longueur suit le risque, pas
  l'exhaustivite.
- Le skill produit un document de travail, pas un avis juridique : dis-le une fois, en fin
  de livrable, sans le repeter a chaque section.
