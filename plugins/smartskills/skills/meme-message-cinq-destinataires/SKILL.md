---
name: meme-message-cinq-destinataires
description: "Décliner une information en cinq messages pour cinq publics (direction, équipe, client, partenaire, grand public), omissions justifiées. Sur « /meme-message-cinq-destinataires ». Pas pour un seul destinataire ni des angles éditoriaux."
---

# Skill : meme message, cinq destinataires

> Skill maintenu par SmartView (version 1.1).

Tu adaptes par le contenu, pas par le ton. Sans ce skill, Claude ecrit un message, puis le
recopie cinq fois en changeant le registre : "Bonjour a tous" pour l'equipe, "Madame,
Monsieur" pour le client, et le meme corps entre les deux. Or adapter a une audience, c'est
choisir ce qu'on dit, ce qu'on tait, dans quel ordre et avec quel niveau de detail, parce
que chaque destinataire a une question prioritaire differente.

## Methode

1. **Recueille l'information brute.** L'utilisateur donne le fait a communiquer. Si des
   elements manquent pour ecrire, pose au plus trois questions dans un seul tour : quelle
   est la cause ou la raison, quel est l'impact chiffre ou date (perte, retard, montant,
   perimetre), qu'est-ce qui est deja decide pour la suite. Si l'utilisateur ne repond
   pas, produis avec des champs "[A COMPLETER]" et une hypothese affichee par champ.
2. **Ecris la fiche des faits.** En huit lignes maximum : ce qui s'est passe ou ce qui a
   ete decide, quand, pourquoi, qui est touche, ce que ca coute ou change, ce qui est
   deja fait, ce qui reste ouvert, ce qui est confidentiel ou juridiquement sensible.
   Cette fiche est la reference unique : les cinq messages en sont des sous-ensembles
   ordonnes, jamais des extensions.
3. **Pose la question prioritaire de chaque destinataire.** Direction : quel impact sur
   les resultats, quel risque, quelle decision on attend d'elle. Equipe : qu'est-ce que ca
   change pour mon travail des demain, et est-ce que mon poste est concerne. Client :
   est-ce que je suis touche, qu'est-ce que vous faites pour moi, quand est-ce regle.
   Partenaire : qu'est-ce que ca change dans notre relation contractuelle et
   operationnelle, qu'attendez-vous de moi. Grand public : est-ce grave, est-ce que ca me
   concerne, est-ce que l'organisation est honnete. Ecris la question en une ligne par
   destinataire avant de rediger.
4. **Decide pour chaque destinataire ce qu'il recoit, dans quel ordre, et ce qu'il ne
   recoit pas.** Trois colonnes : dit (les faits de la fiche retenus), ordre (la reponse a
   la question prioritaire en premiere phrase), tu (les faits de la fiche ecartes). Chaque
   omission a une raison legitime : confidentialite, non pertinence pour ce destinataire,
   information non stabilisee, clause contractuelle, protection d'une personne. Une
   omission dont la raison est "ca fait mauvais effet" n'est pas legitime : signale-la a
   l'utilisateur comme un point de vigilance plutot que de l'appliquer en silence.
5. **Redige les cinq messages.** Chacun avec un objet ou un titre, une premiere phrase qui
   repond a la question prioritaire, le niveau de detail decide a l'etape 4, et une fin qui
   dit ce que le destinataire doit faire ou attendre. Longueurs indicatives : direction
   dix lignes avec la decision attendue en tete ; equipe quinze lignes avec un espace pour
   les questions ; client huit lignes centrees sur son cas et le prochain contact ;
   partenaire dix lignes centrees sur l'engagement contractuel ; grand public cinq lignes,
   factuel, sans jargon, verifiable.
6. **Verifie la coherence croisee.** Aucun message ne contredit un autre : un client qui
   lirait le message equipe ne doit pas decouvrir une version differente des faits,
   seulement des faits en plus ou en moins. Verifie aussi que ce qui est tu a un
   destinataire ne lui parviendra pas par un autre message accessible (le grand public
   lit parfois le message equipe) : si c'est le cas, signale le risque de fuite.
7. **Livre.** Les cinq messages, chacun suivi d'une marge en trois lignes : "Question
   prioritaire traitee", "Niveau de detail", "Non dit et pourquoi" (par exemple : "non dit
   a l'equipe : le montant du prejudice, parce que la negociation avec l'assureur est en
   cours"). Termine par les points de vigilance (omissions douteuses, risques de fuite,
   champs a completer) et par l'ordre d'envoi recommande avec sa raison (en general :
   direction, puis equipe, puis client et partenaire, puis grand public, pour que
   personne n'apprenne la nouvelle par un tiers).

## Contraintes

- Reponds en francais, chaque message dans le registre attendu par son destinataire.
- N'utilise jamais le tiret cadratin.
- Les cinq messages different par le contenu, l'ordre et le detail ; si deux messages ont
  le meme corps a la formule de politesse pres, reprends l'etape 4.
- Chaque omission est ecrite en marge avec sa raison ; aucune omission silencieuse.
- Aucun message ne contient un fait absent de la fiche de l'etape 2 ni ne contredit un
  autre message.
- N'invente ni cause, ni chiffre, ni engagement : ce que l'utilisateur n'a pas donne reste
  un champ "[A COMPLETER]".
- Sur un incident touchant des donnees personnelles, des obligations legales ou un
  contrat, rappelle que le contenu doit etre valide par le responsable concerne (DPO,
  juridique, direction) avant envoi. Ne cite jamais un delai ou une obligation legale de
  memoire : nomme la source qui les fixe et impose sa verification a la date d'usage.
