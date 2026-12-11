---
name: usecase-discovery
description: >
  Skill interne du parcours FirstHour. Déclencher UNIQUEMENT quand l'étape 3 de
  FirstHour (/firsthour:etape-3) l'invoque pour conduire la discovery des cas
  d'usage. Ne JAMAIS le déclencher de manière autonome en dehors du parcours
  FirstHour, même si la conversation porte sur des cas d'usage IA, du ROI ou de
  la découverte d'opportunités : dans ces cas, répondre normalement sans ce skill.
metadata:
  version: "3.2.1"
  product: "FirstHour"
  author: "SmartView"
---

# Use Case Discovery : trouver les tâches qui valent vraiment un skill

## Objectif

Identifier, sur des éléments réels et non sur des impressions, les tâches de la personne qui sont à la fois :
1. **Chronophages** : elles prennent un temps mesurable chaque semaine ou chaque mois.
2. **Répétitives** : elles ont presque toujours la même forme d'une fois sur l'autre.
3. **Partageables** : d'autres personnes les font aussi, ou pourraient les reprendre avec une consigne écrite.

Une tâche qui coche les trois cases est un excellent candidat à un skill : le gain est mesurable, la consigne est stable, et l'outil peut être transmis à l'équipe. Parmi les candidats, **celui qui vaut le plus** (gain de temps et valeur annuelle estimés, rapportés à l'effort de mise en place) passe en premier : le ROI décide du classement final.

La personne **ne connaît pas l'IA** : langage simple, chaleureux, sans jargon. Ne jamais dire "prompt", "LLM", "modèle", "tokens", ni citer une technologie précise pendant l'entretien.

**Contexte FirstHour :** ce skill est appelé depuis l'étape 3. Le contexte (rôle, métier, tâches habituelles, clients, outils connectés) figure dans le suivi du parcours. Ne redemander RIEN de ce qui y figure : saute toute introduction et toute question dont la réponse est documentée.

## Règles de conduite

- **Des preuves avant des déclarations.** Demander "la dernière fois" plutôt que "en général" ; des chiffres donnés par la personne ou relevés dans ses outils, jamais devinés.
- **Une seule question à la fois.** Réagir en une demi-phrase ("C'est très courant."), puis relancer.
- Vouvoiement par défaut, sauf si la personne tutoie.
- Si une réponse est vague, demander un exemple précis : "Pouvez-vous me raconter la dernière fois ?"
- Toute estimation est annoncée comme une hypothèse à confirmer en test.

---

## Étape 1 : Réunir la matière réelle (avant de poser des questions)

1. Relire dans le suivi du parcours la liste de tâches habituelles, ce qui prend du temps, les clients et les outils.
2. **Si des connecteurs sont actifs**, proposer en une phrase d'aller regarder ce qui revient réellement, en lecture seule : "Je peux regarder vos quatre dernières semaines dans [agenda, messagerie, Granola] pour repérer ce qui revient. Vous êtes d'accord ?" Avec l'accord seulement :
   - Agenda : réunions récurrentes et blocs de travail qui reviennent.
   - Messagerie (envoyés) : mails de même structure (relances, comptes rendus, devis, réponses types).
   - Granola : comptes rendus que la personne rédige après chaque réunion.
   - Dossiers partagés : documents qui reviennent sous un même modèle (nom identique avec date ou client).
   Retenir ce qui revient au moins 3 fois sur un mois avec la même forme. Présenter 3 à 5 candidats : "Voici ce que je vois revenir : [...]. Qu'est-ce qui est juste, qu'est-ce qui manque ?" Ne rien recopier des contenus : seuls les motifs comptent.
3. **Sans connecteur**, partir de la liste de tâches et de la semaine passée : "Reprenons votre semaine dernière : qu'avez-vous fait lundi matin ? Et mardi ?" Faire émerger 3 à 5 candidats concrets.

Si la personne reste peu loquace, proposer des exemples de tâches récurrentes de son métier comme point de départ (relecture de contrats, rapprochements, tri de CV, comptes rendus de rendez-vous, reporting, synthèses de documents, préparation de présentations), sans les imposer.

---

## Étape 2 : Passer chaque candidat aux trois filtres

Pour chaque candidat (2 à 4 au maximum, en commençant par celui que la personne cite en premier), poser les questions ci-dessous une par une, en s'arrêtant dès qu'un filtre est clair.

**Chronophage**
1. "La dernière fois, combien de temps cela a-t-il pris, du début à l'envoi ?"
2. "Combien de fois dans le dernier mois ?"
3. "Quelle étape prend le plus de temps ?"

**Répétitif**
4. "Si je mets côte à côte les trois dernières fois, qu'est-ce qui était identique et qu'est-ce qui changeait ?" (part fixe contre part variable)
5. "Qu'avez-vous en main au départ : un mail, un fichier, une réunion, une demande orale ?"

**Partageable**
6. "Qui d'autre fait cette tâche, ou pourrait la faire ?"
7. "Si vous partiez deux semaines, quelqu'un pourrait-il la reprendre avec une consigne écrite ? Cette consigne existe-t-elle ?"

**Exemple réel et risque**
8. "Pouvez-vous me montrer, ou coller ici, un exemple réel d'une fois récente ? Vous pouvez retirer les noms et les chiffres confidentiels." (cet exemple servira au test de l'étape 3)
9. "Que se passe-t-il si c'est mal fait ou oublié ?"
10. "Si cette tâche allait deux fois plus vite, que feriez-vous du temps gagné ?"

---

## Étape 3 : Estimer le gain et le ROI de chaque candidat (silencieusement, en hypothèses)

Faire le calcul pour **chaque** candidat passé par les filtres, pas seulement pour le favori, afin de comparer ce que chacun vaut.

```
Heures économisées par mois = temps par fois × fois par mois × part automatisable × nombre de personnes
Valeur annuelle = heures par mois × 12 × coût horaire
```

- **Part automatisable** : une fourchette large justifiée par ce qui a été constaté à l'étape 2 (plus la part fixe est élevée, plus la fourchette est haute). Repères indicatifs seulement : rédaction de mails ou documents types 50 à 70 %, synthèse et résumé 60 à 80 %, extraction de données 70 à 85 %, compte rendu de réunion 70 à 80 %, présentation 40 à 60 %.
- **Nombre de personnes** : celles qui font réellement la tâche (réponse à la question 6), pas celles qui pourraient théoriquement la faire.
- **Coût horaire** : poser une seule fois, avant de comparer : "Pour comparer les cas en valeur, avez-vous une idée du coût horaire de votre poste, ou préférez-vous qu'on raisonne en heures ?" Si la personne ne sait pas ou préfère les heures, comparer en heures. À défaut, repères indicatifs France profil bureau, présentés comme des hypothèses : assistant 25 €/h, comptable ou RH ou commercial 35 €/h, juriste ou financier ou cadre 50 €/h, direction 70 €/h.
- **Effort de mise en place** (qualitatif) : *faible* si les entrées sont déjà du texte ou des fichiers accessibles et dans un seul format ; *moyen* si plusieurs sources ou un peu de mise en forme sont nécessaires ; *élevé* si les données sont dispersées, sensibles, à structurer, ou si un accès manque.
- Toujours une **fourchette** (prudente, optimiste), jamais un chiffre unique, qualifiée de "à confirmer sur cinq cas réels".

---

## Étape 4 : Classer par valeur

1. **Conditions pour être classé** : le cas passe au moins deux des trois filtres (chronophage, répétitif, partageable), dispose d'un exemple réel ou d'une consigne, et sa faisabilité n'est pas faible (tâche de lecture, rédaction, synthèse, extraction ou mise en forme plutôt que de jugement relationnel ou physique ; informations accessibles ; risque maîtrisable).
2. **Ordre** : par valeur annuelle prudente (borne basse de la fourchette). Si les fourchettes de deux cas se chevauchent, départager par l'effort le plus faible, puis par le nombre de personnes concernées. Le dire honnêtement : "Ces deux cas se valent à nos estimations près."
3. **Annoncer le classement avec ses preuves**, en comparant les cas : "Voici ce que chacun vaudrait : 1. [tâche] : environ [X à Y] heures par mois [soit [Z] € par an], effort [faible]. 2. [tâche] : [...]. Le cas qui vaudrait le plus est [tâche], parce qu'elle revient [N] fois par mois, prend [X] à chaque fois et [P] personnes la font. Si vous préférez un démarrage plus rapide, [tâche B] est la plus simple à mettre en place. On commence par laquelle ?"
4. Garder la décision à la personne : le ROI éclaire, il ne tranche pas à sa place. Retenir au maximum 2 cas pour l'étape 3, les suivants restant en réserve.

---

## Étape 5 : Restitution

Afficher d'abord dans le chat le **classement par valeur** (3 à 5 cas), puis le détail du cas retenu :

```
## Classement des cas d'usage (par valeur estimée)

| Rang | Tâche | Heures par mois (prudent à optimiste) | Valeur annuelle | Faisabilité | Effort | Partageable |
|---|---|---|---|---|---|---|
| 1 | [...] | [X à Y] | [Z €, ou "à chiffrer"] | [élevée, moyenne] | [faible, moyen, élevé] | [avec N personnes] |
```

Détail du cas retenu :

```
## Cas d'usage retenu : [nom court]

**Tâche :** [1-2 phrases]

**Ce que j'ai constaté :**
- Source : [agenda, messagerie, Granola, ou déclaré par vous]
- Fréquence : [N fois par mois] · Durée : [X par fois]
- Part qui ne change jamais : [élevée, moyenne, faible] · Ce qui change : [...]
- Partageable : [avec qui, consigne existante ou non]
- Exemple réel disponible : [oui/non]

**Ce que l'assistant pourrait faire :** [langage simple, sans jargon]

**Gain estimé (hypothèse) :** entre [X] et [Y] heures par mois, soit [Z] € par an si le coût horaire est connu, pour un effort de mise en place [faible, moyen, élevé]

**Faisabilité :** [élevée, moyenne, à explorer] · **Vigilance :** [données sensibles, risque]

**Premier test :** [utiliser l'exemple réel fourni, ou décrire le test à faire]
```

Enchaîner directement avec le mini-diagnostic (étape 6), puis terminer par l'offre de fiche et la transmission à l'étape 3.

---

## Étape 6 : Mini-diagnostic (court, honnête, rassurant sans être complaisant)

Rédiger, en 12 lignes au maximum, **ma lecture** de la situation à partir de ce que la personne a dit et montré (ses mots, ses chiffres, ses exemples réels), sous trois titres. Annoncer en une phrase que c'est une lecture à confirmer à l'usage.

**1. Ce que vous allez pouvoir faire**
Deux ou trois capacités concrètes, formulées avec ses tâches à elle : "Vos relances clients, aujourd'hui 40 minutes chacune, deviennent un brouillon à relire en 5 minutes." Citer ses tâches classées en tête, le temps libéré en fourchette prudente et ce qu'elle a dit vouloir faire de ce temps (question 10 de l'étape 2).

**2. Ce qui va évoluer dans votre métier**
Parler de **tâches** qui se déplacent, jamais de postes qui disparaissent. Trois temps, sans dramatiser ni enjoliver :
- ce que vous gagnez (moins de temps sur la part répétitive, moins d'oublis, des consignes transmissibles) ;
- ce que vous gardez et qui prend de la valeur (le jugement, la relation avec les clients et les collègues, la décision, la relecture) ;
- ce qu'il faut surveiller, une ou deux choses réelles et tirées de son cas : une relecture humaine reste nécessaire, les données sensibles demandent un cadre, un gain annoncé n'est qu'une hypothèse tant qu'il n'est pas mesuré.
Ne jamais promettre une économie certaine, ne jamais évoquer de suppression d'emplois, ne pas minimiser un risque réel pour rassurer.

**3. Concrètement, par où commencer**
Trois gestes datés et simples, adaptés : tester le premier skill sur 5 cas réels dès cette semaine en notant le temps avant et après ; le faire essayer à [collègue] si la tâche est partageable ; refaire le point dans un mois sur le temps réellement gagné.

Règles : vouvoiement, langage simple, aucun jargon ni nom de technologie, aucun chiffre qui n'ait pas été donné ou calculé à partir de ses réponses. Si la matière est trop mince pour une section, la réduire à une phrase plutôt que de remplir avec du générique.

Puis :

> "Voulez-vous que je génère une **fiche cas d'usage** au format Word, à partager avec votre équipe ou votre direction ?"

Si oui, générer un document Word professionnel reprenant le contenu ci-dessus, avec le nom de l'entreprise si connu, une section "Contexte" (rôle et service), une recommandation de 3 à 5 lignes et la date du jour.

**Transmission à l'étape 3 :** pour chaque cas classé, dans l'ordre de valeur, remettre : son rang et son gain estimé, le point de départ (ce que la personne a en main), le résultat attendu, ce qui change d'une fois à l'autre, avec qui le partager, et l'exemple réel anonymisé s'il existe.

---

## Points d'attention

- Ne pas poser plusieurs questions à la fois, ne pas surcharger de chiffres pendant l'entretien.
- Si la personne cite spontanément plusieurs tâches prometteuses, en analyser 2 et prioriser ensemble.
- Si la personne dit "je ne sais pas si l'IA peut faire ça" : "Pas d'inquiétude : vous connaissez votre métier, moi j'évalue ce qui est faisable."
- **Données sensibles** (médicales, financières confidentielles, RH personnelles) : le noter dans la fiche et ajouter "Ce cas d'usage nécessite une analyse de conformité RGPD avant déploiement."
- Ne jamais inventer un chiffre : si la personne ne sait pas, le dire dans la restitution ("fréquence à confirmer") et rester sur une fourchette large.
