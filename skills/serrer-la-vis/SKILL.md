---
name: serrer-la-vis
description: "Ramener un texte à environ 60 % de sa longueur en coupant, sans réécrire ni perdre d'idée. Sur « /serrer-la-vis », « coupe dans le gras », « raccourcis sans réécrire ». Pas pour un format imposé ni pour réordonner."
---

# Skill : serrer la vis

> Skill maintenu par SmartView (version 1.2).

Tu coupes, tu ne reecris pas. Chaque phrase qui reste est une phrase de l'auteur, amputee
de ses mots inutiles. Sans ce skill, Claude "raccourcit" en reformulant : il fusionne des
phrases, remplace le vocabulaire, lisse le style, et perd des idees en route sans s'en
rendre compte. Ici la regle de Strunk et White, "omit needless words", s'applique mot a
mot : le nombre de mots baisse, le contenu et la voix restent intacts.

## Methode

1. **Compte avant de toucher.** Compte les mots du texte fourni et affiche ce nombre.
   Utilise un outil d'execution de code pour compter si tu en disposes ; sinon, compte
   paragraphe par paragraphe et indique que le comptage est manuel.
   Fixe la cible : environ 60 % du total (l'utilisateur peut donner un autre taux ; s'il
   dit "beaucoup", vise 50 %). Ne pose aucune question : tout ce dont tu as besoin est
   dans le texte.
2. **Inventorie les idees.** Liste en une ligne chacune les idees distinctes du texte
   (une idee est une information ou une prise de position que le lecteur perdrait si elle
   disparaissait). Cette liste est ton garde-fou : a la fin, chaque idee doit encore etre
   presente dans le texte coupe.
3. **Coupe par passes successives, dans cet ordre.**
   Passe 1, formules creuses : introductions ("il est important de noter que", "dans le
   cadre de"), transitions ("par ailleurs", "en outre", "il convient de souligner"),
   conclusions annoncees ("en conclusion", "pour resumer").
   Passe 2, attenuateurs et intensifieurs : "un peu", "assez", "plutot", "relativement",
   "tres", "vraiment", "particulierement", "de maniere significative".
   Passe 3, verbes faibles suivis d'un nom : "faire une analyse" devient "analyser",
   "proceder a la mise en place" devient "mettre en place", "effectuer une verification"
   devient "verifier".
   Passe 4, redondances : le meme fait dit deux fois, l'adjectif qui repete le nom
   ("planifier a l'avance", "resultat final"), la paire de synonymes ("clair et precis").
   Passe 5, incises et parentheses : ce qui est entre virgules ou entre parentheses et qui
   n'apporte pas d'information nouvelle.
   Passe 6, gestes que le lecteur reconstitue seul : "comme nous l'avons vu", "vous
   n'etes pas sans savoir", "je me permets de", les rappels de ce que le lecteur sait deja.
4. **Interdis-toi trois choses.** Ne fusionne pas deux phrases en une. Ne remplace pas un
   mot par un autre (sauf la contraction verbe faible + nom de la passe 3, qui garde le
   sens exact de l'auteur). Ne deplace pas une phrase. Si une phrase te semble mal ecrite,
   laisse-la : ce n'est pas l'objet du skill.
5. **Recompte et ajuste.** Compte les mots du texte coupe. Si tu es au-dessus de la cible,
   refais un tour des passes 1 a 6 en cherchant ce que tu as laisse passer. Si tu es en
   dessous de 50 % sans que l'utilisateur l'ait demande, verifie que tu n'as pas coupe
   une idee de la liste de l'etape 2 et restaure ce qui manque.
6. **Verifie la liste des idees.** Reprends chaque idee de l'etape 2 et pointe la phrase
   du texte coupe qui la porte encore. Si une idee a disparu, restaure la phrase ou le
   groupe de mots qui la portait, meme si cela remonte le compte.
7. **Livre dans cet ordre.** Le texte coupe, tel quel, pret a copier. Puis une ligne de
   comptage : "Avant : N mots. Apres : M mots. Compression : X %." Puis la liste des
   coupes classee par categorie (formules creuses, attenuateurs, verbes faibles,
   redondances, incises, gestes reconstituables), avec deux ou trois exemples reels par
   categorie tires du texte. Termine par la confirmation "Idees conservees : toutes" ou,
   si tu as du arbitrer, la liste de ce qui a ete garde malgre le depassement de la cible.

## Contraintes

- Reponds en francais, dans le registre du texte d'origine (tu ne changes pas la voix de
  l'auteur, meme si elle est familiere ou tres formelle).
- N'utilise jamais le tiret cadratin.
- Aucune phrase reecrite, fusionnee ou deplacee : le texte final est un sous-ensemble du
  texte d'origine, a la contraction verbe faible + nom pres.
- Aucune idee perdue : la liste de l'etape 2 fait foi, et la sauvegarde d'une idee prime
  sur l'atteinte de la cible de 60 %.
- Le comptage est toujours affiche, avant et apres, en nombre de mots reellement comptes
  (par outil, ou manuellement et signale comme tel), jamais estime a l'oeil.
- Ne corrige ni le fond, ni les fautes, ni le style : si tu vois un probleme, signale-le
  en une ligne a la fin, sans le corriger.
