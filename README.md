# SmartSkills

Dépôt central des skills et plugins SmartSkills.

## Contenu

- `plugins/smartskills/skills/` : un dossier par skill (chacun avec son `SKILL.md`)
- `plugins/` : un dossier par plugin (format marketplace Claude)
- `.claude-plugin/marketplace.json` : catalogue de la marketplace

## Tout récupérer

```powershell
git clone https://github.com/Remyraja/smartskills.git
```

Pour mettre à jour ensuite : `git pull`.

## Installer un skill

Copier son dossier dans `~/.claude/skills/` :

```powershell
Copy-Item -Recurse plugins\smartskills\skills\<nom-du-skill> $env:USERPROFILE\.claude\skills\
```

## Installer un plugin

Dans Claude Code : `/plugin marketplace add Remyraja/smartskills`, puis `/plugin install <nom>@smartskills`.

### Plugins disponibles (dossiers dans `plugins/`)

- `firsthour`
- `automatiser-linkedin`
- `memo-notion`
- `carrousel-insta`

## Installer toute la marketplace

Ce dépôt est une marketplace (`.claude-plugin/marketplace.json`). Dans Claude Code ou Cowork, ajoutez-la avec `Remyraja/smartskills`, puis installez le plugin voulu. Pour une organisation Claude, un administrateur peut importer les archives `.plugin` téléchargeables sur https://smartskills.smartview.fr (Paramètres de l'organisation > Plugins et skills > Ajouter > Importer un plug-in).

## Skills (74)

| Skill | Description |
|---|---|
| `analyse-morphologique` | Concevoir une offre, une formation ou un modèle tarifaire : boîte morphologique de Zwicky, 3 à 5 configurations viables. |
| `angles-multiples` | Six angles de traitement vraiment différents à partir d'un sujet, d'une étude ou d'un chiffre, chacun avec accroche et audience. |
| `annoncer-un-retard-de-livraison` | Rédiger le message qui annonce un retard de livraison ou de prestation : nouvelle date en tête, mesure compensatoire, une seule excuse. |
| `anonymisation` | Anonymiser un texte avant partage ou envoi à une IA : identifiants directs et indirects, pseudonymes cohérents, table de correspondance s... |
| `aphorisme` | Condenser la réponse en formules courtes, denses et citables, dans l'esprit de Nietzsche ou Cioran. |
| `arbitrage-porte-unique` | Qualifier la réversibilité d'une décision (type 1 ou 2, Bezos) avant de l'analyser, puis calibrer le processus. |
| `autopsie-de-refus` | Analyser un refus commercial ou un appel d'offres perdu pour trouver la raison réelle derrière la raison invoquée. |
| `avis-juridique` | Répondre à une question de droit français ou européen en entreprise, en citant des sources officielles (Légifrance, CNIL, URSSAF) et non ... |
| `biomimetisme` | Résoudre un problème de conception en s'inspirant du vivant : bases AskNature, stratégies biologiques, principes de conception. |
| `business-plan` | Construire un business plan complet et chiffré (trame CCI et Bpifrance, prévisionnel sur 3 ans) sans inventer un chiffre. |
| `ce-que-dit-vraiment-ce-tableau` | Analyser un export Excel ou CSV en séparant ce que les chiffres prouvent de ce qu'on croit y lire. |
| `ce-que-vaut-vraiment-ce-benchmark` | Auditer une grille de comparaison multicritère : critères manquants, doublons, pondération cachée. |
| `charte-ia` | Construire la charte d'usage de l'IA d'une entreprise après un questionnement en trois tours. |
| `chasse-aux-biais` | Annoter un texte de décision en citant la phrase exacte de chaque biais cognitif, avec reformulation neutre. |
| `classe-de-reference` | Corriger une estimation (délai, budget, taux) par la classe de référence des cas comparables, vue extérieure d'abord. |
| `comparateur-fichiers` | Comparer deux fichiers texte ou deux versions et lister toutes les différences ligne par ligne : lieu, avant, après, nature. |
| `decider-sous-incertitude` | Évaluer une décision en séparant qualité du processus et qualité du résultat (Annie Duke). |
| `diagnostic-a-partir-des-symptomes` | Poser des causes rivales classées par probabilité, chacune avec un test sous une semaine, à partir de symptômes (équipe, client, process). |
| `discerner` | Vérifier des informations et débusquer le faux : verdict (vrai, faux, douteux, invérifiable) et meilleure source par affirmation. |
| `du-vrac-a-la-prochaine-etape` | Transformer un vrac de pensées ou de tâches en liste courte, puis en une seule prochaine action de moins de 5 minutes. |
| `duel` | Jouer un contradicteur loyal qui défend la position adverse, pensé pour un duel oral avant présentation, soutenance ou négociation. |
| `duel-de-deux-offres` | Comparer deux devis ou offres au même périmètre, puis trancher avec une condition de bascule. |
| `empathie-tactique` | Préparer une conversation tendue avec les outils de Chris Voss : accusation audit, labels, questions calibrées. |
| `enfant` | Expliquer un sujet comme à un enfant de 4-5 ans, avec des images du quotidien et zéro jargon. |
| `exercices-et-corriges` | Créer exercices d'application, corrigés et erreurs types à partir d'un support de formation existant. |
| `extraire-les-chiffres` | Extraire tous les chiffres d'un rapport dans un tableau unique, puis repérer les incohérences entre eux. |
| `facile-a-lire` | Reformuler un texte en facile à lire et à comprendre (FALC) : phrases courtes, mots simples, sens préservé, pertes signalées. |
| `feedback-sbi` | Structurer un feedback à chaud sur un comportement en quatre temps (Situation, Comportement, Impact, Intention). |
| `fiche-de-lecture` | Tirer d'un livre ou d'un rapport long une fiche : thèse, architecture du raisonnement, concepts, citations, limites. |
| `grille-evaluation-candidat` | Construire une grille de critères pondérés avant de lire les notes d'entretien, puis noter chaque candidat avec ses faits. |
| `hygiene-de-decision` | Structurer un choix entre plusieurs options par le protocole MAP (Kahneman) : critères d'abord, notes critère par critère, jugement globa... |
| `inversion` | Retourner un objectif en question de sabotage pour lister 10 à 15 mécanismes d'échec avec contre-mesures et signaux d'alerte. |
| `ironie-socratique` | Conduire l'utilisateur à trouver lui-même la réponse par des questions, à la manière de Socrate. |
| `manifeste-agile` | Ramener toute question d'agilité au Manifeste Agile avant de parler de framework : dilemme, diagnostic, lancement, explication. |
| `marketing-genius` | Expert marketing : applique le bon framework de 14 livres de référence (Cialdini, Godin, Hormozi, Miller) à positionnement, offre, copywr... |
| `matrice-competences-equipe` | Construire la matrice compétences par personnes d'une équipe, la croiser avec la criticité et repérer les points de rupture. |
| `meme-message-cinq-destinataires` | Décliner une information en cinq messages pour cinq publics (direction, équipe, client, partenaire, grand public), omissions justifiées. |
| `methode-heath` | Passer un message à la grille SUCCESs (Heath, Made to Stick), repérer les deux critères faibles et reformuler. |
| `negociation-raisonnee` | Préparer une négociation par la méthode de Harvard : intérêts, MESORE des deux côtés, options de gain mutuel, critères objectifs. |
| `note-de-cadrage` | Transformer quelques paragraphes flous en note de cadrage : problème, périmètre inclus et exclu, livrables, jalons, critères de réussite. |
| `passage-a-la-contrainte` | Faire tenir un texte dans une contrainte dure (280 signes, une slide, 90 secondes) avec comptage vérifié et abandons expliqués. |
| `passation-de-poste` | Mener un entretien de passation par questions pour extraire le non-écrit, puis rédiger le document pour le successeur. |
| `pensee-laterale` | Débloquer un problème par la pensée latérale de De Bono : provocation PO, déplacement de point de vue, stimuli, six chapeaux. |
| `plan-de-webinaire` | Produire le déroulé minute d'un webinaire : accroche, promesse, trois temps, interactions, appel à l'action, questions à anticiper. |
| `points-de-levier` | Analyser un dysfonctionnement récurrent avec les douze points de levier de Meadows et proposer l'intervention la plus haute atteignable. |
| `pre-mortem` | Appliquer un pré-mortem : se projeter dans l'échec d'un projet ou d'une décision, remonter les causes et signaux d'alerte. |
| `premiers-principes` | Décomposer un coût, un délai ou une contrainte jusqu'aux éléments irréductibles, puis recomposer et chiffrer l'écart. |
| `prompt-craft` | Transformer une demande floue en prompt CRAFT (Contexte, Rôle, Action, Format, Ton) prêt à copier, après quelques questions ciblées. |
| `prompt-gpt-image` | Transformer une idée d'image floue en prompt précis pour GPT Image 2.0 (OpenAI), après quelques questions. |
| `protocole-de-desaccord` | Classer une objection sur la hiérarchie du désaccord de Paul Graham et réfuter seulement son point central. |
| `pyramide-minto` | Restructurer une note ou un mail long selon la pyramide de Minto : recommandation en tête, SCQA, arguments MECE. |
| `questions-restees-sans-reponse` | Lister les questions qu'un document soulève sans les traiter, rattachées à leur passage et classées par ce qu'elles bloquent. |
| `radical-candor` | Dire quelque chose de désagréable à un collaborateur : repérer le quadrant et reformuler en franchise bienveillante (Kim Scott). |
| `rasoirs` | Éclairer une situation confuse par quatre rasoirs dans l'ordre (Hitchens, Ockham, Hanlon, Chesterton) et dire lequel tranche. |
| `reperer-mes-trous` | L'utilisateur explique un sujet, le skill repère où un terme technique remplace une explication et pose la question qui comble chaque tro... |
| `repondre-a-une-reclamation` | Rédiger la réponse écrite à un client mécontent : polie, reconnaît le désagrément sans admettre une faute non établie, issue concrète datée. |
| `reponse-negative-candidat` | Transformer une note de refus interne en mail envoyable au candidat, sans motif risqué juridiquement. |
| `reussir-un-pitch` | Construire un pitch oral prêt à dire selon Oren Klaff (Pitch Anything), minuté sur la durée accordée. |
| `rhetorique` | Renforcer un argument face à un interlocuteur réel (Aristote, Toulmin, Perelman, Schopenhauer) : convaincre, répondre à une objection, co... |
| `sans-ia` | Écrire en évitant les marqueurs d'un texte généré par IA : formulations lisses, structures régulières, conclusions creuses, sur-formatage. |
| `scamper` | Appliquer les sept opérateurs SCAMPER à une offre, un process ou un format existant, avec 3 à 5 idées par opérateur. |
| `script-de-demonstration` | Écrire le script minute d'une démo en direct : clics, phrases à dire, écrans à éviter, plan B. |
| `seo-expert` | Optimiser un texte existant pour le référencement naturel : intention de recherche, E-E-A-T, title, meta, titres, liens internes. |
| `serrer-la-vis` | Ramener un texte à environ 60 % de sa longueur en coupant, sans réécrire ni perdre d'idée. |
| `steelman` | Reconstruire la position adverse dans sa version la plus forte, puis aider à y répondre. |
| `technique-vers-comite-direction` | Transformer une note technique ou un audit en page de décision pour un comité non technique : enjeu, options, coût, risque, décision atte... |
| `test-de-solidite-dun-plan` | Disséquer un plan ou une roadmap écrite : chemin critique réel, hypothèses cachées, dépendance à une personne, point de rupture probable. |
| `ticket-vers-article` | Transformer un ticket de support résolu en article de centre d'aide conçu pour être trouvé (KCS), sans donnée personnelle. |
| `trame-de-formation` | Concevoir le déroulé pédagogique d'une formation (sujet, durée, public) selon les neuf événements de Gagné, après questions de cadrage. |
| `transfert-de-domaine` | Débloquer un problème en cherchant trois domaines éloignés où la même structure a été résolue, puis vérifier ce qui se transpose. |
| `trous-dans-le-dossier` | Relire un dossier (candidature, appel d'offres, financement) avec la grille de son lecteur et lister ce qui manque, par gravité. |
| `usecase-discovery` | Mener un entretien guidé avec un métier qui ne connaît pas l'IA pour trouver la tâche qui mérite l'IA et produire une fiche de cas d'usage. |
| `verifier-la-disponibilite-dun-nom` | Vérifier réellement la disponibilité d'un nom de marque ou de société (INPI, domaines, réseaux) via navigateur ou recherche web. |
| `wrap` | Refuser une question binaire et appliquer WRAP (Heath, Decisive) : élargir les options, tester, prendre du recul, se préparer à avoir tort. |
