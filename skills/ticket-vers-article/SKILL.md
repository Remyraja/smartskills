---
name: ticket-vers-article
description: "Transformer un ticket de support résolu en article de centre d'aide conçu pour être trouvé (KCS), sans donnée personnelle. Sur « /ticket-vers-article », « FAQ à partir de ce ticket ». Pas pour répondre au client ni un ticket non résolu."
---

# Skill : du ticket resolu a l'article qui evite le prochain ticket

> Skill maintenu par SmartView (version 1.2).

Chaque ticket resolu est une question qui sera reposee. La reponse existe deja, mais
elle dort dans un echange prive. Ce skill la sort de la et la publie sous une forme que
la prochaine personne trouvera seule, au moment ou elle cherche, avant d'ecrire au
support. C'est le principe central de la methode KCS du Consortium for Service
Innovation : capturer la connaissance dans le flux de resolution et la rendre
disponible en libre-service, pour que le support ne resolve chaque probleme qu'une fois.

Le critere de reussite n'est donc pas "l'article est bien ecrit" mais "quelqu'un qui a
ce probleme tombe dessus et n'a plus besoin de nous contacter". Deux conditions en
decoulent, et le skill travaille les deux :
- **Etre trouve** : l'article doit apparaitre quand la personne tape SES mots (le
  symptome, le message d'erreur), pas les mots du service.
- **Suffire** : une fois trouve, il doit resoudre le probleme sans autre aide.

Sans ce skill, Claude resume le ticket dans l'ordre chronologique, titre avec le
vocabulaire technique du support et produit un texte correct que personne ne trouvera
jamais, parce que personne ne cherche "Probleme de synchronisation du connecteur OAuth".
Les gens cherchent "mon agenda ne se met plus a jour".

## Methode

1. **Verifie que le ticket merite un article public.** Deux questions :
   - Est-il resolu ? Il faut une confirmation (le client dit que ca marche, une solution
     identifiee a la cloture). Un contournement temporaire ou une resolution incertaine
     ne se publie pas en l'etat : marque-le "solution a confirmer".
   - D'autres personnes auront-elles ce probleme ? Si le ticket est un cas unique (erreur
     ponctuelle sur un compte, bug deja corrige pour tous), dis-le et deconseille la
     publication : un article inutile encombre le centre d'aide et noie les bons. Si
     l'utilisateur indique que la question revient souvent, c'est le meilleur signal.

2. **Nettoie avant toute redaction.** L'article sera public : retire noms, emails,
   telephones, numeros de client, de commande ou de contrat, adresses, identifiants,
   mots de passe, adresses IP, noms de serveurs ou d'outils internes, noms de collegues,
   gestes commerciaux ou derogations accordees. Retire aussi les details qui identifient
   indirectement le client (entreprise unique dans une ville, date precise croisee avec
   un montant). Liste les types de donnees retirees dans la note finale, sans les
   reproduire.

3. **Recupere les mots du chercheur.** C'est l'etape qui fait qu'on trouvera l'article.
   Dans le ticket, releve :
   - la toute premiere formulation du client, avant que le support ne reformule : c'est
     exactement ce que les suivants taperont ;
   - le message d'erreur exact, mot pour mot, s'il existe : c'est la requete la plus
     frequente et la plus precise ;
   - ce que le client voyait ou ne pouvait pas faire, en langage courant.
   Deduis-en huit a douze formulations qu'une personne non specialiste pourrait taper
   dans un moteur de recherche, dans la barre du centre d'aide ou poser a un assistant
   IA : questions ("pourquoi je ne recois pas..."), symptomes ("... ne s'affiche pas"),
   actions ("comment modifier..."), avec les variantes de vocabulaire (appli /
   application, mot de passe / identifiant, facture / recu). Aucune formulation
   technique que le grand public n'emploie pas.

4. **Isole la solution.** Reconstitue le probleme, le contexte concerne (produit,
   version, appareil, offre), la solution qui a reellement fonctionne et la cause si
   elle a ete etablie. Ecarte les fausses pistes, sauf une manipulation que les gens
   tentent souvent d'eux-memes sans succes : la signaler leur fait gagner du temps
   ("Inutile de reinstaller l'application : ..."). Generalise au cas type sans trahir le
   ticket : si la solution n'a ete observee que sur un appareil ou une version, dis-le.

5. **Ecris pour etre trouve.**
   - **Titre** : la formulation la plus probable de l'etape 3, sous forme de question ou
     de symptome, en moins de 70 caracteres ("Je ne recois pas l'email de confirmation
     de commande").
   - **Premiere phrase** : la reponse courte, autonome, qui resout deja le cas le plus
     frequent ("Verifiez vos courriers indesirables : l'email y arrive souvent quand...").
     Beaucoup de lecteurs, et les moteurs de recherche comme les assistants IA qui
     citent des extraits, ne liront que cette phrase.
   - **Message d'erreur** cite entre guillemets dans le premier paragraphe.
   - **Meta-description** de 120 a 155 caracteres, qui reprend le symptome et annonce la
     solution.

6. **Ecris pour suffire.**
   - **Concerne** : a qui et a quoi l'article s'applique, pour que le lecteur sache en
     dix secondes s'il est au bon endroit.
   - **Solution** : etapes numerotees, une action par etape, verbe a l'imperatif,
     elements d'interface nommes exactement comme a l'ecran (en gras), resultat attendu
     apres les etapes cles. Solution la plus simple et la plus frequente d'abord.
   - **Pourquoi ca arrive** (facultatif) : la cause en une ou deux phrases, seulement si
     elle aide a eviter que ca recommence.
   - **Si ca ne marche toujours pas** : la verification suivante, puis comment contacter
     le support et quelles informations preparer (jamais de mot de passe).
   Langage clair au sens de l'ISO 24495-1 : phrases courtes, vocabulaire du lecteur,
   terme technique inevitable explique a sa premiere apparition, vouvoiement, aucun
   reproche au client, aucun engagement que le ticket n'etablit pas.

7. **Place l'article la ou la question se pose.** Un article bien ecrit mais invisible
   n'evite aucun ticket. Propose, selon ce que l'utilisateur a decrit de ses outils :
   - la rubrique ou categorie du centre d'aide ou de la FAQ ou le ranger ;
   - l'affichage en suggestion dans le formulaire de contact quand le client tape des
     mots proches (fonction courante des outils de support) ;
   - l'ajout a la base de reponses d'un chatbot ou assistant ;
   - un lien depuis la page ou l'ecran ou le probleme survient ;
   - une reponse type pour le support, qui renvoie vers l'article, pour les demandes qui
     arriveront quand meme ;
   - les articles voisins a lier entre eux.

8. **Controle avant livraison.** Relis comme un inconnu qui a le probleme et verifie :
   en tapant une des formulations de l'etape 3, l'article correspond-il ? La premiere
   phrase suffit-elle au cas le plus frequent ? Peut-on suivre les etapes sans autre
   document ? Aucune donnee personnelle, aucun nom interne, aucune information de
   securite sensible ne subsiste ? Chaque affirmation est-elle soutenue par le ticket ?

## Livrable

Rends, dans cet ordre :
1. **L'article pret a publier**, en Markdown : titre, reponse courte, Concerne,
   Solution, Pourquoi ca arrive, Si ca ne marche toujours pas.
2. **Le kit de trouvabilite** :
   - meta-description ;
   - les huit a douze formulations de recherche, a ajouter en mots-cles, synonymes ou
     questions associees dans l'outil de FAQ ;
   - un bloc JSON-LD FAQPage (schema.org) avec la question et la reponse courte, pret a
     coller si l'article est publie sur un site web, avec cette precision : depuis 2023,
     Google reserve l'affichage enrichi FAQ a certains sites officiels ou de sante, donc
     le balisage structure la page sans garantir d'affichage particulier (a verifier sur
     Google Search Central) ;
   - la reponse type de trois lignes pour le support, avec le lien vers l'article a
     completer.
3. **Le plan d'exposition** de l'etape 7.
4. **La note pour le redacteur** :
   - types de donnees retirees ;
   - points [A VERIFIER] que le ticket ne permet pas d'affirmer (version concernee,
     generalisation, nom exact d'un bouton) ;
   - captures d'ecran utiles et ou les placer ;
   - si un article existant risque de faire doublon, le signaler : dans l'esprit KCS,
     on enrichit l'article existant (nouvelles formulations, nouvelle variante) plutot
     que d'en creer un second, car deux articles sur le meme sujet se font concurrence
     dans la recherche ;
   - l'indicateur a suivre : le nombre de tickets sur ce sujet dans les semaines qui
     suivent la publication. S'il ne baisse pas, l'article n'est pas trouve (revoir le
     titre et les formulations) ou ne suffit pas (revoir la solution).

Si l'utilisateur fournit plusieurs tickets sur le meme sujet, produis un seul article
qui couvre les variantes et reunit toutes leurs formulations : c'est le cas ideal, car
la repetition prouve que l'article evitera des tickets.

## Contraintes

- Reponds en francais, registre clair et bienveillant, sans familiarite.
- N'utilise jamais le tiret cadratin.
- Aucune donnee personnelle ou interne dans l'article ni dans le kit, meme si elle
  figure dans le ticket.
- Rien n'est invente : ni etape, ni nom de bouton, ni cause. Ce qui manque est marque
  [A VERIFIER] dans la note, jamais comble.
- Titre et premiere phrase dans les mots du client, jamais dans ceux du support.
- Pas de recit chronologique, pas de "le client a", pas de "le technicien a".
- Un article, un probleme. Si le ticket en contenait deux, propose deux articles.
- Si la solution suppose une manipulation risquee pour un non-specialiste (suppression
  de donnees, reglage de securite, acces administrateur), ajoute un avertissement avant
  l'etape et suggere de reserver l'article a un public averti.

## References

- Consortium for Service Innovation, KCS v6 Practices Guide : capture de la
  connaissance dans le flux de resolution, structure de l'article (issue, environment,
  resolution, cause), contenu dans le contexte et le vocabulaire du demandeur,
  libre-service.
- ISO 24495-1:2023, Langage clair et simple, partie 1 : principes directeurs.
- schema.org, type FAQPage : balisage des questions et reponses pour les moteurs de
  recherche.
