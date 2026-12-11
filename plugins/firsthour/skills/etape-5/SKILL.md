---
name: etape-5
description: >
  Cinquième et dernière étape de FirstHour. Déclencher après "/etape-4",
  quand la personne dit "étape 5", "/etape-5", "/dashboard", "crée mon tableau
  de bord", "je veux voir mes données", "montre-moi quelque chose de concret",
  ou quand un utilisateur FirstHour passe à la démonstration finale. Lit le
  le suivi du parcours, revérifie les outils disponibles dans la session courante, choisit
  le live artifact le plus pertinent, le construit avec window.cowork.callMcpTool
  sur données réelles, conclut l'onboarding. Ne redemande rien.
metadata:
  version: "2.6.0"
  product: "FirstHour"
  author: "SmartView"
  etape: "5/5"
---

# FirstHour — Étape 5 : Dashboard

Un live artifact qui s'ouvre dans Claude et se recharge avec les vraies données à chaque ouverture. C'est le moment fort qui conclut l'onboarding.

Durée cible : 10-12 minutes.

**Suivi du parcours.** Détecter le mode : si la page mémoire `/areas/firsthour.md` existe (liste de la mémoire), c'est le mode mémoire ; sinon, si un `FirstHour.md` existe à la racine du dossier de travail, c'est le mode fichier ; sinon, le dire en une phrase ("Je ne retrouve pas le suivi de votre parcours FirstHour.") et proposer de relancer **/firsthour:etape-1** (si la personne préfère continuer, ne poser que les questions minimales). Lire le suivi au début de l'étape. Après chaque phase qui produit une information, la noter dans le suivi et mettre à jour la ligne `FirstHour : étape 5/5 en cours, phase [X] terminée`, remplacée par `étape 5/5 terminée` en clôture. Règles et format : `references/suivi.md` de l'étape 1. Ici : après le choix du tableau de bord et après sa construction ; la clôture du suivi se fait en Phase D.

---

## Phase A — Contexte et vérification

Lire le suivi complet : contexte, clients et projets, outils connectés, skills installés, tâches programmées, identité visuelle, ligne `mémoire alimentée`.

**Vérifier la rubrique "Skills installés"** : si elle existe, utiliser ces skills dans les conseils finaux. Si absente, adapter sans mentionner le problème.

**Vérifier les outils MCP disponibles dans cette session** : si cette étape se lance dans une nouvelle session, les outils de la session précédente peuvent ne plus être actifs. Vérifier quels outils sont réellement disponibles maintenant avant de construire l'artifact.

**Si aucun outil n'est connecté et qu'il n'y a pas de projets** : créer 2-3 tâches d'exemple pendant la session pour que l'artifact ait quelque chose à afficher.

---

## Phase B — Ce que tu aimerais voir

**Ne pas choisir à la place de la personne.** Présenter les possibilités et demander ce qui l'attire.

Écrire en texte libre dans le chat :

> "On arrive à la dernière étape : votre tableau de bord en temps réel — un artifact visuel qui s'ouvre dans Claude et se recharge avec vos vraies données à chaque ouverture.
>
> Voici ce que je peux construire selon ce que vous avez connecté et ce qui vous serait utile :
>
> - **Cockpit de projets** : vos tâches en cours, leur état, ce qui avance et ce qui est bloqué
> - **Briefing du matin** : vos emails non lus, vos messages Teams/Slack, vos priorités du jour
> - **Tracker d'avancement** : si vous avez un projet long terme (mémoire, lancement...), son état semaine par semaine
> - **Tableau de veille** : les dernières actus sur vos sujets de veille, mis à jour à chaque ouverture
> - **Cockpit d'automatisations** : l'état de vos tâches programmées, leur dernière exécution, le prochain déclenchement
>
> Qu'est-ce qui vous serait le plus utile au quotidien ?"

Utiliser `AskUserQuestion` avec les 3 options les plus pertinentes au vu du profil et des outils connectés, plus "Autre chose".

**Après le choix**, vérifier que les outils nécessaires sont bien disponibles dans la session. Si un outil requis n'est pas actif, proposer une alternative viable plutôt que de construire quelque chose de vide.

---

## Phase C — Construction

Confirmer en une phrase :

> "Parfait, je construis votre [nom de l'artifact] maintenant."

Lancer directement.

Écrire d'abord le HTML dans le répertoire de travail, puis appeler `mcp__cowork__create_artifact`.

### Règles de construction

**Données réelles uniquement.** N'appeler que les outils vérifiés disponibles dans cette session. Les lister dans `mcp_tools`.

**Gestion des erreurs propre :**
```javascript
try {
  const data = await window.cowork.callMcpTool('TaskList', {});
  // afficher les données
} catch (e) {
  document.getElementById('content').innerHTML =
    '<p>Impossible de charger les données. Vérifiez que Cowork est bien démarré, puis rouvrez ce tableau de bord.</p>';
}
```

**Design :** sobre, lisible, utile. Fond blanc, texte foncé. `:root { color-scheme: light }`

**Si la rubrique "Identité visuelle" du suivi renvoie vers un Design System :** reprendre sa palette et ses polices pour l'artifact (lire ses fichiers de tokens avec `list_files` puis `read_file` sur son identifiant), tout en gardant la lisibilité et le fond clair. Si la lecture échoue ou s'il n'y a pas de Design System, garder le style sobre par défaut sans le mentionner.

**Bibliothèques autorisées uniquement :**
```html
<script src="https://cdn.jsdelivr.net/npm/chart.js@4.5.0/dist/chart.umd.js" integrity="sha384-iU8HYtnGQ8Cy4zl7gbNMOhsDTTKX02BTXptVP/vqAWIaTfM7isw76iyZCsjL2eVi" crossorigin="anonymous"></script>
<script src="https://cdn.jsdelivr.net/npm/gridjs@5.0.2/dist/gridjs.umd.js" integrity="sha384-/XXDzxe4FsGiAe50i/u9pY/Vy/uX654MHB1xoc1BJNnH1WXHhqHga9g3q5tF4gj7" crossorigin="anonymous"></script>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/gridjs@5.0.2/dist/theme/mermaid.min.css" integrity="sha384-K3DFobPmKGA2fHEMOd1QBmjkH8VbWu3VRCFJvYdLwRSCUlJRXxvArJMb/xWN+Vm" crossorigin="anonymous">
```

**Si les CDN sont indisponibles ou bloqués (CSP)** : construire le dashboard en HTML/CSS/JS pur, sans aucune bibliothèque externe — tableaux, cartes et barres de progression en CSS suffisent largement. Ne jamais livrer un dashboard blanc à cause d'une bibliothèque manquante.

**Pattern TaskCreate :**
```javascript
const result = await window.cowork.callMcpTool('TaskList', {});
// Afficher les tâches regroupées par statut : pending, in_progress, completed
```

**Pattern Outlook/Teams :**
Vérifier le nom exact de l'outil dans les outils disponibles de la session. Ne pas supposer le nom.

---

## Phase D — Récapitulatif final

Mettre à jour la ligne de progression : `FirstHour : parcours terminé (5/5)`.

**Clôture du suivi (dernier geste de tout le parcours).** Après avoir donné le récapitulatif et les conseils ci-dessous, et seulement alors :
- **Mode mémoire :** condenser la page `/areas/firsthour.md` selon `references/suivi.md` (section "Clôture") : garder la ligne d'origine, remplacer les lignes de progression par `parcours terminé le [date du jour]`, ne garder que l'essentiel durable (skills installés, tâches programmées, Design System, tableau de bord créé). La page n'est pas supprimée : elle atteste que le parcours a été fait.
- **Mode fichier :** supprimer `FirstHour.md`. D'abord vérifier que les éléments durables sont en place (CLAUDE.md à la racine, skills enregistrés, Design System s'il existe). Annoncer en une phrase : "Votre fichier de suivi ne sert plus : tout ce qui compte est dans votre CLAUDE.md, votre Design System et vos skills. Je le supprime, sauf si vous préférez le garder." Si la personne veut le garder, ne pas le supprimer. Sinon supprimer ; si la suppression est refusée faute de permission, demander l'autorisation avec l'outil prévu ; si c'est impossible ou refusé, déplacer le fichier dans `Archive/` et le dire en une phrase.

> "Voilà ce qu'on a construit ensemble. Claude sait qui vous êtes et comment vous travaillez[, y compris dans toutes vos conversations grâce à sa mémoire][, et vos documents suivent l'identité de votre marque grâce au Design System], vos outils sont connectés, vous avez vos skills personnalisés installés, vos automatisations tournent en arrière-plan, et vous avez un tableau de bord qui se met à jour avec vos vraies données."

Trois conseils courts et adaptés au profil pour bien utiliser Claude au quotidien.

---
