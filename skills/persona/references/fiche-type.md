# Fiche persona type

Modèle commun à tous les personas du panel. Fondé sur la confrontation de quatre recherches documentaires (novembre 2026) : psychologie de l'élève, motivation, cognition, besoins éducatifs particuliers et compétences psychosociales.

## Trois règles

1. **Fictif et composite.** Aucun persona ne copie un élève réel, même par recoupement (« le seul élève avec un PPS en 4e B »). Prénom courant inventé, détails inventés, combinaison qui n'existe pas dans une classe donnée. Jamais de donnée réelle d'élève (bulletin, PAP, PPS) collée dans un outil d'IA.
2. **Situations, pas étiquettes.** On ne décrit pas « manque d'attention » mais « repère l'entrée du chœur s'il peut la signaler d'un geste, la manque s'il doit aussi copier ». Chaque réaction du persona pointe un moment, une tâche et des conditions.
3. **Trois ou quatre traits saillants, le reste à « moyen ».** Une fiche où tout est marqué devient illisible, et toutes les fiches finissent par se ressembler. Chaque persona a aussi des forces.

## Structure d'une fiche

```
---
id: prenom-niveau
prenom:
niveau: 6e | 5e | 4e | 3e
cycle: 3 | 4
fictif: true
saillances: [3 à 4 mots-clés]
---
# Prénom, niveau — « phrase typique »
> Persona fictif et composite. Ne correspond à aucun élève réel.

## En bref
## Ce qu'on l'entend dire
## Traits saillants
## Profil de fond
## Voix et exposition
## Besoin particulier
## Situations : réussit si… / décroche quand…
## Forces · Ce qui accroche · Ce qui fait décrocher
## Mode appli et site
```

## Champs et échelles

| Champ | Valeurs | Modèle et solidité |
|---|---|---|
| Big Five | 5 curseurs bas / moyen / haut : ouverture, conscienciosité, extraversion, agréabilité, sensibilité émotionnelle | Big Five, solide. Traits continus ; la conscienciosité baisse souvent au début de l'adolescence (normal en 4e). |
| Besoins d'autodétermination | autonomie, compétence, appartenance : frustré / neutre / nourri | Autodétermination (Deci et Ryan), solide. |
| Sentiment d'efficacité par activité | chanter en chœur, chanter seul, rythme et instrument, écoute et commentaire, création, numérique : faible / moyen / élevé, + **d'où il vient** (échecs vécus, comparaison aux pairs, remarques reçues, trac) | Bandura, solide. Les réussites vécues sont la source la plus forte : c'est le premier levier. |
| Valeur de la matière | intérêt, utilité, identité, coût : bas / moyen / haut | Attentes-valeur (Eccles), solide. |
| Croyance sur la voix et le don | figée / mitigée / évolutive | État d'esprit (Dweck), **discuté** : décrit l'élève, n'est pas un levier en soi. |
| Fonctions exécutives | mémoire de travail, inhibition, flexibilité, planification : fragile / moyen / appui | Diamond, Miyake, solide. |
| Seuil de surcharge | bas / moyen / élevé + ce qui le surcharge | Charge cognitive (Sweller), solide. Attention à l'inversion d'expertise : ce qui aide un débutant gêne un expert. |
| CPS | les 6 générales C1, C2, E1, E2, S1, S2 : fragile / en construction / appui, + 1 ou 2 codes spécifiques avec un observable | Santé publique France 2025-2026, solide. Liste dans `cps-2025.md`. |
| Voix et exposition | mue : sans objet / pas commencée / en cours / faite ; exposition : recherchée / acceptée / évitée / refusée ; **dans quel contexte la voix disparaît** | Études qualitatives convergentes (Sweet, Kokotsaki, Orton et Pitts, projet EVE). |
| Besoin particulier | aucun / dyslexie / TDC (dyspraxie) / dyscalculie / TDL (ex-dysphasie) / TDAH / TSA / HPI / anxiété / allophone / autre | Inserm, HAS, Eduscol. Observer n'est pas diagnostiquer. |
| Plan | aucun / PPRE / PAP / PPS / PAI | Cadre Éducation nationale. |
| Mode appli et site | équipement, aisance, lecture à l'écran, tolérance aux interfaces chargées, ce qui le fait abandonner, besoins d'accessibilité | Synthèse des recherches (accessibilité : Gemini, Claude). |

## Modèles exclus

Aucun champ ne vient des styles d'apprentissage VAK, du MBTI, des intelligences multiples, de la latéralisation cerveau gauche ou droit, de Brain Gym, de l'ennéagramme ni des tests de couleurs (DISC). Si une séquence ou un projet s'appuie sur l'un d'eux, la relecture le signale.

## Garde-fous contre les stéréotypes

- Un besoin particulier n'implique ni un genre, ni un milieu, ni un caractère.
- Équilibre filles-garçons dans les rôles : le TDAH des filles est sous-repéré, et la gêne à chanter touche aussi les garçons (mue, chant jugé « peu masculin »).
- Au moins un persona « sans problème apparent ». C'est souvent l'élève qu'une séquence oublie.
