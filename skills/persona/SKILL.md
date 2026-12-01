---
name: persona
description: Fait relire une séquence d'éducation musicale (collège, 6e à 3e) ou un projet d'appli ou de site par un panel de 19 élèves fictifs et composites, fondés sur des modèles validés et les compétences psychosociales (CPS) 2025. Simule chaque étape élève par élève, fait remonter les frictions, propose des compromis avec un indicateur d'accès et un indicateur d'apprentissage, propose d'écrire la section « Relecture personas » dans le fichier de la séquence et produit une fenêtre de visualisation. À utiliser quand l'utilisateur dit « persona », « relecture personas », « fais relire ma séquence par les élèves », « challenge ma séance », « teste ce parcours avec les élèves », ou présente une séquence ou une maquette d'appli à éprouver.
---

# Persona : relecture par un panel d'élèves fictifs

Le panel joue les élèves. Il ne juge pas la séquence : il la **vit**, étape par étape, et montre où chaque profil réussit, fragilise ou décroche. La synthèse propose des compromis qui gardent l'objectif d'apprentissage.

## Fichiers du skill

| Fichier | Rôle |
|---|---|
| `panel/*.md` | Les 19 fiches personas (structure dans `references/fiche-type.md`). `panel/README.md` donne la vue d'ensemble. |
| `references/fiche-type.md` | Les trois règles, les champs et les modèles exclus. |
| `references/cps-2025.md` | Les 20 CPS spécifiques (codes C1.1 à S2.2). |
| `references/sorties.md` | Le format JSON de la fenêtre et le format de la section « Relecture personas ». **À lire avant d'écrire une sortie.** |
| `scripts/build_viewer.py` | Transforme le JSON en page HTML autonome, à côté du JSON. |
| `references/modele-sequence.md` | Le format de séquence le plus confortable pour une relecture. |
| `exemples/` | Une séquence d'exemple et sa relecture (`exemple-techno-3e.json`). |
| `viewer/panel.html` | Présentation du panel : s'ouvre par double-clic. |

## Règles qui ne se discutent pas

1. **Les personas sont fictifs.** Si l'utilisateur colle des données réelles d'élèves (noms, bulletins, PAP, PPS, comptes rendus), ne pas les utiliser : expliquer que le panel sert justement à ne pas en avoir besoin, et proposer de travailler avec le persona le plus proche.
2. **Chaque réaction s'appuie sur la fiche.** L'état d'un persona à une étape vient d'une ligne précise de sa fiche (« Réussit si », « Décroche quand », traits, voix et exposition). Si la fiche ne dit rien de la situation, déduire prudemment du profil de fond, et ne pas inventer de trouble ni de trait nouveau.
3. **Pas de diagnostic.** On décrit des situations et des obstacles modifiables, jamais l'élève comme un problème.
4. **Le compromis garde l'objectif.** On change le chemin (modalité, consigne, support, durée, rôle), pas la cible d'apprentissage. Un compromis qui supprime la difficulté musicale visée n'en est pas un.
5. **Modèles exclus.** Si la séquence ou le projet s'appuie sur les styles VAK, le MBTI, les intelligences multiples, le cerveau gauche ou droit, Brain Gym, l'ennéagramme ou le DISC, le signaler dans la synthèse, sans polémique.

## Choisir le mode

- **Séquence** : un fichier de séquence (Markdown, texte, document, diaporama), une note d'un dossier de notes, ou un déroulé collé dans la conversation.
- **Appli ou site** : une maquette, des captures, une URL locale, une description d'écrans ou un parcours utilisateur.

Si ce n'est pas clair, poser la question en une phrase.

## Mode séquence

### 1. Lire la séquence

- Si la séquence est dans un dossier de notes qui a ses propres règles (un `CLAUDE.md`, un index), les respecter et ne lire que la note demandée.
- Le format le plus confortable est celui de `references/modele-sequence.md` : déroulé en tableau **Séance · Contenu · Activité · Modalité · Consigne élève · Durée**, plus Objectifs, Compétences visées, Matériel, Évaluation. Tout autre format convient : en extraire les étapes, et poser les questions ci-dessous s'il manque l'essentiel.
- Vérifier le **public** : le panel ne contient que des collégiens. Si la séance vise d'autres publics (lycée, adultes, formation d'enseignants), le dire et proposer de la relire telle qu'elle serait menée avec une classe de collège.
- Demander quelles séances relire si ce n'est pas dit (par défaut : toutes celles qui sont renseignées).
- **Si une séance à relire est trop brève** (colonnes Activité, Modalité ou Consigne élève vides, séance résumée en un mot), poser **deux ou trois questions au maximum, en un seul message** : ce que font les élèves, seuls ou à plusieurs, la consigne telle qu'elle est dite, ce qui est évalué. Ne pas simuler sur du vide. Une séance vide qu'on ne relit pas : la signaler en une ligne, sans questions.
- Une consigne présente mais floue (« Organisez-vous ») n'appelle pas de question : c'est souvent une friction en soi. Ne poser une question que si la réponse change la simulation (par exemple : qui forme les groupes ?). Sinon, faire une **hypothèse explicite** et l'écrire dans la friction.
- **Étapes** : une ligne du déroulé = une étape. Ne découper une ligne que si sa consigne enchaîne elle-même des phases distinctes (écouter puis écrire, répéter puis présenter). Ne pas inventer de phases pour atteindre un nombre. Quand plusieurs séances sont relues, préfixer le titre de l'étape par la séance (« S2 · Création »).
- **Aménagements des plans** (PAP, PPS) : ce qui appartient à l'élève (casque antibruit, ordinateur, synthèse vocale) est supposé présent. Ce qui dépend de la conception de la séance (consignes fractionnées, supports fournis, temps adapté) est jugé d'après la séquence. L'AESH n'est supposée présente que si l'utilisateur le dit ; sinon, le noter comme hypothèse.

### 2. Choisir les personas

- Par défaut, **8 personas** : ceux dont les fiches réagissent le plus aux activités et modalités de la séance. Méthode : pour chaque étape, compter pour chaque fiche les lignes qui s'appliquent (« Décroche quand » = 2 points, « Réussit si » = 1 point) ; garder les meilleurs totaux.
- **Éviter les doublons** : si deux personas feraient remonter la même friction pour la même raison (Léo et Lina sur l'écrit, Maëlys et Sarah sur le bruit), en garder un et citer l'autre dans la friction (« vaut aussi pour Sarah »).
- Toujours inclure **Lucas** (l'élève sans problème apparent, que les séquences perdent sans bruit) et au moins un persona pour qui la séance est une force.
- **Les profils voyagent d'un niveau à l'autre.** Pour une séance de 3e, Nathan garde son besoin, son plan, ses traits et ses situations ; seuls l'âge, le vocabulaire et les références changent (il parle comme un élève de 3e). Dans la fenêtre, le niveau affiché est celui de la fiche (« profil 6e »).
- L'utilisateur peut demander tout le panel ou nommer des personas : suivre sa demande. Dire en une ligne lesquels sont retenus et pourquoi.

### 3. Simuler

Pour chaque étape et chaque persona retenu :

- **état** : `engage` (dans l'activité et en train d'apprendre), `fragile` (présent mais l'apprentissage visé n'a pas lieu, ou tient à peu de chose), `decroche` (sort de l'activité, fait autre chose, se fige, ou s'oppose).
- **pense** : une phrase, à la première personne, dans les mots d'un élève de cet âge. Ce qu'il ne dirait pas à voix haute.
- **fait** : ce qu'un enseignant observerait. Concret et visible.

Puis les **interactions** : quand deux profils se percutent ou s'aident. Type, au choix : `aide`, `coopère`, `perturbe`, `coupe la parole`, `prend la place`, `recadre`, `copie`, `se moque`, `invisibilise`. Au plus quatre par étape, seulement celles qui changent quelque chose pour l'apprentissage.

Rester crédible : une séance bien construite a beaucoup d'élèves engagés. Ne pas forcer les décrochages pour avoir des frictions.

### 4. Synthétiser

- **Frictions** (3 à 6), classées par priorité. Score = somme sur les personas touchés (décroché = 2, fragile = 1). À score égal, la plus facile à corriger d'abord. Une friction qui fait sortir un élève de l'activité (bruit, exposition, exclusion du groupe) figure toujours dans les trois premières. Pour chacune :
  - le moment précis (séance, étape) et les personas touchés ;
  - **pourquoi** : le mécanisme, en une ou deux phrases (charge cognitive, sentiment d'efficacité, exposition, fonctions exécutives…) ;
  - **compromis** : la modification la plus petite qui lève l'obstacle ;
  - **indicateur d'accès** : comment voir, en classe, que l'élève a pu entrer dans la tâche ;
  - **indicateur d'apprentissage** : la tâche qui prouverait qu'il a appris, sur un cas nouveau ;
  - les **CPS** sollicitées, avec leur code (`references/cps-2025.md`) et le persona concerné ; plusieurs séparées par « · ».
- **Ce qui marche déjà** : 3 à 5 points à garder, avec le persona qui le montre.
- **Remarques sur la séquence** (facultatif, trois lignes au plus) : ce qui n'est pas une friction pour un élève mais saute aux yeux en relisant (durées qui ne font pas le total, échauffement placé en fin de séance, barème qui ne mesure pas l'objectif).
- Ne pas réécrire la séquence. Proposer ; l'enseignant décide.

### 5. Produire les sorties

Lire `references/sorties.md`, puis :

1. **Fenêtre** : écrire le JSON dans le dossier `relectures-personas/` du répertoire de travail (le créer au besoin), sous le nom `<AAAA-MM-JJ>-<slug>.json`, puis lancer
   `python "<dossier de ce skill>/scripts/build_viewer.py" relectures-personas/<fichier>.json`
   où `<dossier de ce skill>` est le dossier qui contient ce SKILL.md (sous Windows, essayer `py` si `python` est introuvable ; sans Python, donner la relecture dans la conversation seulement).
   Le script écrit la page `.html` à côté du JSON, portraits compris : elle s'ouvre par double-clic et peut être envoyée telle quelle. Ne jamais écrire dans le dossier du skill : il peut être remplacé à chaque mise à jour.
2. **Réponse dans la conversation** : les personas retenus, les frictions prioritaires en quelques lignes, les remarques éventuelles et le chemin complet de la page.
3. **Fichier de la séquence** : s'il s'agit d'un fichier texte ou Markdown, proposer d'y écrire la section « Relecture personas » et, s'il a un en-tête YAML, de renseigner `relecture_personas:` (date du jour). **Écrire seulement après le oui** : la séquence appartient à l'enseignant. Remplacer le contenu de la section s'il existe déjà, ne rien toucher d'autre. Sinon (diaporama, document, texte collé), donner la section dans la conversation.

## Mode appli ou site

Même démarche, avec ces différences :

- Les **étapes** sont les écrans ou les actions du parcours (ouvrir, créer un compte, comprendre la consigne, faire la tâche, enregistrer, partager, revenir plus tard).
- Chaque persona s'appuie d'abord sur sa section **« Mode appli et site »** (équipement, ce qui le fait abandonner, ce dont il a besoin), puis sur son profil.
- `decroche` veut dire : abandonne le parcours, ou le termine sans avoir fait ce que l'outil visait.
- Pour l'accessibilité, citer le critère WCAG 2.2 concerné quand il y en a un clair (sous-titres, contraste, taille des cibles, pas de lecture automatique, alternatives au glisser-déposer).
- Les compromis portent sur l'interface ; les indicateurs deviennent : l'élève atteint-il l'étape (accès) et réussit-il la tâche visée par l'outil (apprentissage ou usage).
- **Public** : le panel ne contient que des élèves. Si le projet vise aussi des parents, des collègues ou des clients, le dire et ne pas les simuler avec des élèves.
- Pas d'écriture dans une note de séquence. La fenêtre est produite de la même façon.

## Limites à rappeler quand c'est utile

Le panel aide à anticiper ; il ne remplace ni l'observation des vrais élèves ni l'avis des personnes qui les accompagnent (AESH, enseignant référent, orthophoniste). Dix-neuf profils ne couvrent pas une classe : le panel ne contient pas encore de profil avec handicap moteur, trouble visuel, trouble de l'humeur ou TOC.
