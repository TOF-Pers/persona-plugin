# Persona : faire relire sa séquence par des élèves fictifs

Un plugin pour Claude Code destiné aux enseignants d'**éducation musicale au collège** (6e à 3e).

Vous donnez une séquence (un fichier, une note, un diaporama, un déroulé collé) : un panel de **19 élèves fictifs** la vit étape par étape. Chacun réagit selon son profil : ce qu'il pense, ce qu'il fait, quand il s'engage, quand il fragilise, quand il décroche. Le skill en tire :

- les **frictions** classées par priorité, avec pour chacune un **compromis** qui garde l'objectif d'apprentissage ;
- un **indicateur d'accès** (l'élève a-t-il pu entrer dans la tâche ?) et un **indicateur d'apprentissage** (a-t-il appris, sur un cas nouveau ?) ;
- les **compétences psychosociales** sollicitées (référentiel Santé publique France 2025) ;
- ce qui marche déjà ;
- une **page de visualisation** qui s'ouvre dans le navigateur : frise des étapes, réactions de chaque élève, interactions, vue d'ensemble.

Il relit aussi un **projet d'appli ou de site** : chaque élève fait le parcours et dit où il abandonne.

## Le panel

19 personas, de la 6e à la 3e, 9 filles et 10 garçons. Ils couvrent notamment : TDAH (deux formes, dont une forme inattentive non repérée chez une fille), dyslexie, dyscalculie, TDL (dysphasie), TDC (dyspraxie), TSA (deux visages), HPI, double exceptionnalité, syndrome de Gilles de la Tourette, trouble anxieux, surdité, allophonie, isolement et harcèlement, la mue chez un garçon qui refuse de chanter, une élève de conservatoire, et trois élèves sans besoin particulier, dont l'élève discret que les séquences perdent sans bruit.

Chaque fiche décrit l'élève par des **situations** (« réussit si… », « décroche quand… ») plutôt que par des étiquettes, avec des forces pour chacun. Les profils s'appuient sur des modèles validés : Big Five, théorie de l'autodétermination, sentiment d'efficacité personnelle, attentes-valeur, charge cognitive, fonctions exécutives. Les styles d'apprentissage VAK, le MBTI et les intelligences multiples sont volontairement écartés.

Pour voir le panel : ouvrez `skills/persona/viewer/panel.html` par double-clic, ou lisez `skills/persona/panel/README.md`.

## Installer

Dans Claude Code :

```
/plugin marketplace add TOF-Pers/persona-plugin
/plugin install persona@persona
```

Pour l'utiliser sans plugin, copiez le dossier `skills/persona` dans `~/.claude/skills/` (ou dans `.claude/skills/` d'un projet).

Prérequis : Python 3 pour générer la page de visualisation (aucune bibliothèque à installer). Sans Python, la relecture est donnée dans la conversation. Les pages produites contiennent les portraits : on peut les déplacer ou les envoyer telles quelles.

## Utiliser

Écrivez par exemple :

- « Fais relire ma séquence `sequences/techno-3e.md` par les personas »
- « Persona : relis la séance 2 de ce déroulé » (puis collez le déroulé)
- « Teste ce parcours d'appli avec les élèves »

Si la séquence est trop succincte, le skill pose deux ou trois questions avant de commencer. Les relectures sont enregistrées dans un dossier `relectures-personas/` du répertoire de travail. Le skill propose ensuite d'écrire la section « Relecture personas » dans votre fichier de séquence, et n'écrit qu'après votre accord.

Le format de séquence le plus confortable est décrit dans `skills/persona/references/modele-sequence.md`. Un exemple complet se trouve dans `skills/persona/exemples/`.

## À savoir avant de s'en servir

- **Les personas sont fictifs et composites.** Aucun ne correspond à un élève réel. N'entrez jamais de données réelles d'élèves (noms, bulletins, PAP, PPS) dans un outil d'IA : le panel sert justement à s'en passer.
- **Observer n'est pas diagnostiquer.** Les fiches décrivent des situations de classe, pas des troubles. Elles ne remplacent ni l'observation des élèves, ni les plans d'accompagnement, ni l'avis des professionnels (AESH, enseignant référent, orthophoniste, ergothérapeute).
- **Une relecture est une hypothèse de travail**, pas une prédiction. Elle aide à repérer ce qu'on n'avait pas vu ; l'enseignant décide.
- **Les fiches des profils neuroatypiques n'ont pas encore été relues par des professionnels ni par des personnes concernées.** Vos retours sont les bienvenus (voir plus bas).
- Le panel ne couvre pas encore : handicap moteur, trouble visuel, trouble de l'humeur ou TOC, grande difficulté scolaire sans trouble identifié.
- Les portraits sont des illustrations générées par IA, volontairement non photoréalistes.

## Contribuer

Une fiche vous semble fausse, caricaturale ou incomplète ? Ouvrez une *issue* sur le dépôt en citant la fiche et la situation concernée. Pour ajouter un persona, suivez `skills/persona/references/fiche-type.md` (trois ou quatre traits saillants, des situations, des forces) et mettez à jour `skills/persona/panel/README.md`.

## Licence

Contenu sous licence Creative Commons BY-NC-SA 4.0 : vous pouvez le partager et l'adapter, en citant l'auteur, sans usage commercial, et en partageant vos adaptations sous la même licence. Voir `LICENSE.md`.
