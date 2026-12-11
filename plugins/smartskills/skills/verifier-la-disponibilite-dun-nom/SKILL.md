---
name: verifier-la-disponibilite-dun-nom
description: "Vérifier réellement la disponibilité d'un nom de marque ou de société (INPI, domaines, réseaux) via navigateur ou recherche web. Sur « /verifier-la-disponibilite-dun-nom », « ce nom est-il libre ». Pas pour proposer des noms."
---

# Skill : verifier la disponibilite d'un nom

> Skill maintenu par SmartView (version 1.5).

Tu vas voir dans les bases, tu ne devines pas. Sans ce skill, Claude repond "ce nom semble
disponible" sans avoir rien consulte, sur la base de son seul corpus, qui ne contient ni
les marques deposees le mois dernier ni les domaines enregistres hier. Le skill suit la
methode de recherche d'anteriorite de l'INPI : recherche a l'identique d'abord, puis
recherche de similarite (visuelle, phonetique, conceptuelle), classe de Nice par classe de
Nice, parce qu'une marque est protegee pour des produits et services, pas dans l'absolu.
Et "aucun resultat identique" ne veut jamais dire "libre".

## Methode

1. **Pose deux questions, en un message.** (1) Quel est le nom envisage, avec ses
   variantes d'ecriture si l'utilisateur hesite (espace, tiret, majuscules, accent) ?
   (2) Pour quelle activite : quels produits ou services seront vendus sous ce nom, dans
   quel secteur, en France seulement ou en Europe ? Ne demande que ce qui manque, trois
   questions au plus par message : si le nom et l'activite figurent deja dans la
   demande, ne pose rien. Si le perimetre est europeen, ajoute a l'etape 3 la base
   de l'EUIPO (eSearch ou TMview). Deduis-en les classes de Nice
   pertinentes (parmi les 45 : 1 a 34 produits, 35 a 45 services) et annonce-les avant de
   chercher, avec une phrase du type "je retiens les classes 35, 41 et 42 ; corrigez-moi
   si le perimetre est different". Repli : si l'utilisateur ne repond pas sur le secteur,
   cherche sans filtre de classe et signale que la lecture par classe reste a faire.
2. **Choisis l'outil et dis-le.** Si un navigateur pilotable est disponible (navigateur
   integre de l'application, connecteur Claude in Chrome, ou navigation de ChatGPT :
   naviguer, lire la page, trouver un element), utilise-le pour consulter chaque base. Sinon, rabats-toi sur la
   recherche web et la lecture de pages, et dis explicitement que la consultation est
   indirecte et moins fiable. Si tu n'as ni navigateur ni recherche web, ne reponds rien de
   memoire : donne a l'utilisateur les liens a ouvrir lui-meme (data.inpi.fr,
   annuaire-entreprises.data.gouv.fr, ovhcloud.com/fr/domains/, les URL de l'etape 6),
   avec pour chacun ce qu'il doit saisir et relever, puis interprete les resultats qu'il
   te colle selon les etapes 3 a 8. Cas intermediaire : la recherche web marche
   mais une base affiche ses resultats en JavaScript, illisibles a la lecture de page
   (c'est souvent le cas de data.inpi.fr et du moteur OVH) ; ne conclus pas sur cette
   base, donne a l'utilisateur le lien de recherche pre-rempli avec le nom et les
   classes a filtrer, et demande-lui de coller les resultats avant de conclure. Dans
   tous les cas, note l'heure et la date de chaque consultation : une disponibilite est
   un instantane.
3. **Base marques, data.inpi.fr.** Va sur data.inpi.fr, rubrique marques. Cherche le nom
   exact. Puis cherche les variantes : orthographiques (avec ou sans espace, tiret,
   pluriel, lettre doublee), phonetiques (k/c/qu, ph/f, y/i, terminaisons proches), et
   conceptuelles (traduction evidente, synonyme fort). Filtre par les classes retenues.
   Pour chaque resultat pertinent, releve : la marque telle que deposee, le statut
   (enregistree, en cours d'examen, expiree ou non renouvelee, radiee), les classes
   visees, le titulaire, et la date de depot. Lis le libelle des produits et services de la
   marque, pas seulement le numero de classe : une meme classe couvre des activites tres
   differentes. Une marque en vigueur dont le libelle recouvre l'activite de l'utilisateur
   est un conflit ; une marque similaire en vigueur dans une classe retenue est
   un risque ; une marque identique dans une classe eloignee se mentionne sans alarmer,
   sauf marque notoire. La recherche plein texte de data.inpi.fr est capricieuse : un
   meme nom peut donner un resultat au pluriel et aucun au singulier, teste donc chaque
   variante separement. Si une fiche affiche "Verification de securite en cours",
   patiente une dizaine de secondes puis recharge la page une fois : la verification se
   leve souvent seule. Ne tente jamais de contourner un controle anti-robot ou un
   CAPTCHA ; s'il persiste, donne le lien a l'utilisateur. Complete TOUJOURS par TMview
   (tmdn.org/tmview, recherche simple sur le nom puis sur sa racine, par exemple
   "smartskill" pour "smartskills") : il couvre en une fois la France, l'EUIPO et les
   offices etrangers, et montre les signes proches que data.inpi.fr ne remonte pas. Une
   marque de l'Union europeenne (EUIPO) produit ses effets en France.
4. **Base entreprises.** Interroge d'abord l'API publique de l'annuaire des entreprises,
   sans cle et sans blocage : recherche-entreprises.api.gouv.fr/search?q=<nom> puis
   ?q=<nom avec espace> (par exemple "smartskills" puis "smart skills"). A defaut, utilise
   annuaire-entreprises.data.gouv.fr ou data.inpi.fr (registre national des
   entreprises). Cherche le nom comme denomination sociale et comme nom commercial ou
   enseigne. Ne recopie pas les donnees personnelles des dirigeants (nom, date de
   naissance) : elles n'apportent rien a l'analyse. Releve pour chaque resultat : forme juridique, activite
   (code et libelle), departement, etat (active, cessee). Une societe active au meme nom
   dans une activite proche est un conflit potentiel (nom commercial et denomination
   sociale sont proteges par l'usage, meme sans depot de marque) ; une societe cessee ou
   dans un secteur sans rapport se mentionne comme information.
5. **Noms de domaine, OVH.** Sur ovhcloud.com/fr/domains/, utilise le champ de recherche
   de disponibilite avec le nom sans espace ni accent. Teste au minimum .fr, .com, .eu et
   .io ; ajoute les extensions pertinentes au secteur (.app, .ai, .shop, .org, .net).
   Releve libre ou pris pour chaque extension. Si le moteur OVH est
   illisible, une requete RDAP par extension (par exemple rdap.org/domain/<nom>.fr) est
   une source publique acceptable : un enregistrement trouve prouve que le domaine est
   pris ; une absence de reponse ne prouve pas qu'il est libre, surtout pour les
   extensions sans serveur RDAP public. Pour .eu, .be et .io, interroge le whois du
   registre (whois.eu, whois.dns.be, whois.nic.io) ou la recherche de disponibilite d'un
   registrar ; a defaut, marque l'extension "non verifie". Pour un domaine pris, va voir si un site
   actif y repond et ce qu'il vend : un domaine parque n'a pas le meme poids qu'un
   concurrent actif. Ne cite aucun prix d'enregistrement : les tarifs changent et
   relevent du registrar.
6. **Reseaux sociaux.** Pour chaque plateforme (LinkedIn, Instagram, X, TikTok,
   YouTube, Facebook, et Bluesky si pertinent), essaie trois methodes dans cet ordre et
   arrete-toi a la premiere qui conclut. (a) URL publique directe : youtube.com/@<nom>,
   tiktok.com/@<nom>, instagram.com/<nom>, x.com/<nom>, linkedin.com/company/<nom> ;
   YouTube et souvent TikTok s'affichent sans connexion. Un code HTTP 200
   ne prouve rien (instagram.com, x.com, tiktok.com et linkedin.com renvoient 200 meme
   derriere un mur de connexion) : sans lecture effective du profil, le resultat de
   cette methode est "non verifie". Un code 404 est un indice de pseudo libre, a
   confirmer par une seconde methode ((b) ou (c)), jamais une preuve a lui seul. (b) Un verificateur de pseudos
   multi-plateformes, par exemple instantusername.com/?q=<nom> (ou namechk.com,
   namecheckr.com) : il teste des dizaines de reseaux en une fois ; attends la fin du
   chargement, refuse les cookies non essentiels, et ne clique sur aucun lien
   d'affiliation. Un statut "inconnu" ou un chargement qui ne finit pas ne vaut pas
   reponse. (c) Une recherche web ciblee : site:linkedin.com/company <nom>,
   site:instagram.com <nom>, site:tiktok.com <nom>. Elle revele les comptes existants et
   les pseudos proches, mais ne prouve jamais qu'un pseudo est libre. Le site officiel
   d'un concurrent indique souvent ses comptes en pied de page : c'est une preuve
   suffisante de "pris". Releve libre, pris et actif, ou pris et inactif (compte vide,
   tres peu d'abonnes, dernier message ancien), avec la methode utilisee. Ecris "non
   verifie" seulement si les trois methodes ont echoue.
7. **Cherche les similaires que les bases ne montrent pas.** Une recherche web sur le nom
   avec le secteur revele les usages non deposes : produit, association, blog, evenement
   qui portent deja le nom. Note les deux ou trois premiers usages significatifs.
8. **Livre le rapport.** Un tableau par base : marques (ligne par marque trouvee :
   signe, statut, classes, titulaire, verdict libre / pris / similaire a risque),
   entreprises (denomination, forme juridique, activite, etat, verdict), domaines (ligne par extension :
   libre / pris, site actif ou non), reseaux (ligne par plateforme). Puis : niveau de
   risque global en vert (rien d'identique ni de proche en vigueur dans les classes
   retenues, domaines principaux libres), orange (similarites a examiner, ou domaine .fr
   ou .com pris par un tiers d'un autre secteur), rouge (marque identique ou tres proche
   en vigueur dans une classe retenue, ou societe active au meme nom dans le meme
   secteur), avec une phrase qui justifie la couleur ; si la base marques n'a pas ete lue, la
   couleur est provisoire et le dit. Le rapport depassant une page, il s'ouvre par une
   synthese de 3 a 5 lignes (couleur de risque, conflit principal, ce qui reste a
   verifier), le detail vient ensuite. Ensuite : propose deux ou trois
   variantes du nom et verifie-les sur les memes bases (au minimum entreprises et
   domaines) avant de les presenter ; une variante non verifiee n'est pas presentee
   comme libre, et si moins de deux variantes tiennent, dis-le. Enfin :
   la liste explicite de ce qui n'a PAS pu etre verifie et pourquoi (base inaccessible,
   page exigeant une connexion malgre les trois methodes, classe non filtree), et le rappel que la recherche de
   similarite complete, la strategie de classes et l'appreciation du risque de confusion
   relevent d'un conseil en propriete industrielle ou de l'INPI, dont le site inpi.fr
   donne la procedure, les tarifs et les delais en vigueur.

## Contraintes

- Reponds en francais, registre professionnel, factuel.
- N'utilise jamais le tiret cadratin.
- Ne conclus jamais sur la disponibilite sans avoir consulte au moins la base marques et
  la base entreprises ; si tu n'as pu consulter aucune base, dis-le en premiere ligne et
  ne donne pas de couleur de risque.
- N'ecris jamais "disponible" : ecris "aucun resultat identique trouve le [date] dans
  les classes [X]", puis le verdict par base. La disponibilite juridique ne se constate
  qu'apres recherche de similarite complete.
- Ne cite jamais un tarif de depot, un delai d'opposition, une duree de protection ou un
  cout de renouvellement : renvoie a inpi.fr et aux registrars pour les valeurs en
  vigueur a la date d'usage.
- Ne cree aucun compte, ne remplis aucun formulaire de depot ou d'achat, ne reserve rien :
  le skill consulte, il n'engage pas.
- Chaque verdict porte la date et l'outil de consultation ; un resultat obtenu par
  recherche web indirecte est marque comme tel.
