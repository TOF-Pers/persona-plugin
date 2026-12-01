# Formats de sortie

Deux sorties : le **JSON de la fenêtre** (transformé en page HTML par `scripts/build_viewer.py`) et la **section « Relecture personas »** du fichier de séquence. Exemple complet : `exemples/exemple-techno-3e.json`.

## 1. JSON de la fenêtre

Fichier : `relectures-personas/<AAAA-MM-JJ>-<slug>.json`, dans le répertoire de travail, encodé en UTF-8. Le slug : le sujet court de la séquence, le niveau et les séances relues, en minuscules, sans accents, mots séparés par des tirets (par exemple `2026-11-29-techno-3e-s1-s2`).

```json
{
  "titre": "La techno, de Détroit à Berlin — séance 1",
  "classe": "3e · 55 min · éducation musicale",
  "mode": "sequence",
  "date": "2026-11-29",
  "source": "sequences/techno-3e.md",
  "personas": ["ines-6e", "nathan-6e", "lucas-5e", "leo-5e"],
  "etapes": [
    {
      "titre": "Écoute d'un extrait",
      "activite": "Écoute",
      "modalite": "Classe entière, individuel",
      "duree": "10 min",
      "consigne": "« Écoutez l'extrait et notez dans l'ordre les instruments qui entrent. »",
      "reactions": {
        "ines-6e": {"etat": "engage", "pense": "…", "fait": "…"}
      },
      "interactions": [
        {"de": "nathan-6e", "vers": "ines-6e", "type": "perturbe", "texte": "…"}
      ]
    }
  ],
  "frictions": [
    {
      "titre": "Écouter et écrire en même temps",
      "etape": "Étape 1",
      "touche": ["nathan-6e", "leo-5e"],
      "pourquoi": "…",
      "compromis": "…",
      "acces": "…",
      "apprentissage": "…",
      "cps": "C2.2 Gérer ses impulsions (Nathan)"
    }
  ],
  "forces": ["…"],
  "remarques": ["La séance 1 totalise 45 min pour 55 prévues."]
}
```

Règles :

- `personas` : les **id** des fiches (`prenom-niveau`, nom du fichier sans `.md`). Le script retrouve le prénom, le niveau et le portrait dans `panel/`.
- `etat` : exactement `engage`, `fragile` ou `decroche`.
- Chaque étape a une réaction pour **chaque** persona de la liste.
- `interactions` peut être vide (`[]`). `de` et `vers` sont des id de la liste. `type` est pris dans la liste du SKILL.md (`aide`, `coopère`, `perturbe`, `coupe la parole`, `prend la place`, `recadre`, `copie`, `se moque`, `invisibilise`).
- `etape` d'une friction : « Étape 3 » si une seule séance est relue, « S2 · étape 5 » sinon ; plusieurs étapes : « Étapes 3 et 4 ».
- `classe` : niveau, durée de la séance et matière (« 3e · 55 min · éducation musicale »). `source` : chemin du fichier de séquence, ou « texte collé ».
- `mode` : `sequence` ou `appli`. En mode appli, `activite` décrit l'action à l'écran, `modalite` l'appareil et le contexte (par exemple « smartphone, seul, à la maison »).
- `remarques` est facultatif (liste vide ou absente si rien à signaler).
- Les textes sont du texte brut : pas de Markdown ni de HTML.

## 2. Section « Relecture personas »

Remplace le contenu sous `## Relecture personas` dans la note de séquence (en gardant le commentaire HTML du modèle s'il y est). Dans l'en-tête, `relecture_personas: AAAA-MM-JJ`.

```markdown
## Relecture personas
<!-- Rempli par le skill Persona : frictions par persona, compromis proposés, priorités. -->
Relue le 2026-11-29 · séances 1 et 2 · personas : Inès, Nathan, Lucas, Léo, Hugo, Maëlys, Clara, Jade.
Fenêtre : `<chemin complet de la page .html produite par le script>`

### À reprendre en priorité
1. **Écouter et écrire en même temps** (S1 · étape 1 ; Nathan, Léo, Jade). Une longue écoute avec écriture simultanée sature la mémoire de travail.
   - Compromis : trois écoutes courtes, une chose à repérer à chaque fois, l'écriture après la musique.
   - Accès : chaque élève lève la main à l'entrée de la couche demandée.
   - Apprentissage : sur un nouvel extrait, remettre les couches dans l'ordre (étiquettes ou oral).
   - CPS : C2.2 Gérer ses impulsions (Nathan).
2. …

### Ce qui marche déjà
- La création numérique engage Hugo, d'habitude en retrait.
- …

### Remarques sur la séquence
- La séance 1 totalise 45 min pour 55 prévues.
```

La partie « Remarques » est facultative.

Règles : pas de `[ ] # ^ |` dans les titres ; prénoms des personas seulement, jamais de vrais élèves ; phrases courtes.
