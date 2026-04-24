# Find a PhD — France Supplement

France-specific sources and procedures for §6 of the PhD Research Assistant
skill. Load this file when country = France.

## Portails de recherche de thèse (§6.2 supplement)

- **ADUM** — portail officiel de toutes les écoles doctorales
  - URL: https://www.adum.fr/as/ed/page.pl?site=adum&page=offres
  - Recherche: `site:adum.fr sujet thèse [domaine] [année]`
- **ABG** (Association Bernard Gregory) — CIFRE + académique
  - Recherche: `site:abg.asso.fr offre thèse [domaine]`
- **Recherche libre**: `"offre de thèse" OR "sujet de thèse" [domaine] [année]`

Table étendue (ajouter colonne Source + Directeur):
```
| # | Titre | Labo / ED | Ville | Financement | Directeur | Deadline | Source | Lien |
|---|-------|-----------|-------|------------|-----------|---------|--------|------|
```

## Recherche de directeurs de thèse via theses.fr (§6.3 supplement)

### API theses.fr
- Directeurs par mot-clé:
  `web_fetch` → `https://theses.fr/api/v1/personnes?q=[keywords]&role=directeur`
- Thèses en cours (directeur peut encadrer):
  `web_fetch` → `https://theses.fr/api/v1/theses?q=[keywords]&statut=enCours`
- Fallback web_search:
  - `site:theses.fr "[domaine]" directeur de thèse`
  - `site:theses.fr "[keyword]" encadrant`

Pour chaque directeur, extraire: nom, établissement, école doctorale,
nombre de thèses encadrées, domaine(s), lien `https://theses.fr/[idref]`.

Table superviseurs France:
```
| Superviseur | Établissement | École Doctorale | Domaine | Thèses encadrées | Lien theses.fr |
|-------------|--------------|-----------------|---------|-----------------|----------------|
```

## Checklist candidature française (§6.5 supplement)

- [ ] CV académique (2 pages max)
- [ ] Lettre de motivation (1 page, adressée au directeur de thèse)
- [ ] Relevés de notes M1 + M2 (ou équivalent)
- [ ] Diplômes certifiés (ou attestation de réussite)
- [ ] Projet de recherche (2–4 pages, aligné sur le sujet proposé)
- [ ] Lettres de recommandation (2, dont 1 directeur de M2)
- [ ] Justificatif de financement (contrat doctoral / CIFRE / bourse)

### Routes de financement
- **Contrat doctoral** (public) → école doctorale, candidature mai–juin,
  démarrage octobre
- **CIFRE** → dossier ABG + accord entreprise + laboratoire d'accueil
- **Bourses étrangères** → Campus France, PAUSE, vérifier éligibilité

### Template cold email (version française)
```
Objet : Candidature à une thèse de doctorat — [Domaine] — [Nom candidat]

Madame / Monsieur [Nom directeur],

J'ai lu avec grand intérêt vos travaux sur [sujet précis d'un article récent],
notamment [résultat ou approche spécifique]. Dans le cadre de ma recherche sur
[question du candidat], je pense qu'une collaboration autour de [angle commun]
pourrait constituer un terrain de thèse solide.

Je suis actuellement [situation : M2, ingénieur, post-doc…] et je souhaite
démarrer une thèse en [année/semestre]. Seriez-vous disponible pour un entretien
de 20 minutes ?

Je joins mon CV et une note d'intention de 2 pages.

Cordialement, [Prénom Nom]
```
