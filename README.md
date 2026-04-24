# 🎓 Neurodivergent PhD Research Assistant

> A full-cycle academic research skill for Claude — built for doctoral researchers, designed from the ground up to be neurodivergent-friendly.

---

## What it does

This skill turns Claude into a senior research mentor that guides you from a rough idea to a publishable article — covering every stage of the PhD workflow. It adapts its communication style to your cognitive profile and responds in your language automatically.

---

## Features

### 📚 Research Workflow (§1–§5)

| Stage | What happens |
|-------|-------------|
| **§1 Question Framing** | Transforms a vague topic into a precise, defensible research question using the FINER test. Produces 2–3 candidate questions with hypothesis, success criteria, and risk. |
| **§2 Literature Search** | Systematic search via **Consensus MCP** (peer-reviewed papers). Multi-query strategy with synonym variants. Outputs a structured paper inventory table. |
| **§3 Gap Analysis** | Builds a coverage matrix (✅ / ⚠️ / ❌ / ❓) across dimensions of the problem. Validates each gap with 3 search phrasings. Ranks gaps by confidence × impact. |
| **§4 Article Proposition** | Produces an Article Concept Card (claim, novelty, evidence plan) + 3 target venues with deadlines + a differentiation statement ready for the Introduction. |
| **§5 Paper Structure** | Section-by-section skeleton with purpose, key content, and length estimates. Includes a contribution checklist. Hands off to `paper-writing` skill when ready. |

---

### 🔍 Find a PhD Position (§6)

- **Indeed MCP** — searches open PhD and doctoral researcher positions by field and country
- **theses.fr API** — finds active *directeurs de thèse* and *thèses en cours* in France
- **ADUM + ABG** — French doctoral portals for funded positions
- **LinkedIn + academic web search** — supervisor profiling with research focus summary
- **Supervisor Cards** — personalised 3-sentence research proposal per supervisor, ranked by fit
- **Cold email templates** — in the user's language, referencing a specific paper by the supervisor
- **France-specific checklist** — pièces à fournir, contrat doctoral, CIFRE, Campus France

See `references/find-phd-france.md` for the full France supplement.

---

### 🧪 Research Design (§7)

Full methodology guide covering:

- **Paradigm selection** — positivist / interpretivist / pragmatist; deductive / inductive / abductive
- **Strategy selection** — experiment, survey, case study, ethnography, action research, systematic review, mixed methods
- **Quantitative design** — power analysis, validated scale sourcing, statistical test selection table (t-test, ANOVA, regression, SEM…), APA 7 reporting
- **Qualitative design** — purposive sampling, semi-structured interview guide generator, observation grid, thematic / grounded theory / IPA / discourse analysis
- **Questionnaire builder** — construct map → validated scales (via Consensus) → full draft ready for Google Forms / Qualtrics / LimeSurvey
- **Data analysis plan** — step-by-step: cleaning, descriptives, assumption checks, main analyses, robustness, effect sizes
- **Applied / action research** — action research cycle, Design Science Research (Hevner 2004)

See `references/research-design.md` for the full guide.

---

### 🔬 Text & Qualitative Analysis — NVivo-style (§8)

A real Python analysis engine (`scripts/analyze.py`) that runs on your data files.

| Module | Output | NVivo equivalent |
|--------|--------|-----------------|
| `freq` | Word frequency, bigrams, TF-IDF per document | Word frequency query |
| `sentiment` | Polarity + subjectivity per segment (TextBlob) | Sentiment analysis |
| `topics` | LDA unsupervised topic clusters (sklearn) | Auto-code by theme |
| `kwic` | Keyword-in-context concordance | Word tree / KWIC |
| `code` | AI-assisted open or deductive coding via **Claude API** | Node coding |
| `matrix` | Codes × documents heatmap | Coding matrix query |

**Quick start:**
```bash
# Explore: frequency + sentiment + topics
python scripts/analyze.py --file interviews.csv --col text --lang fr \
    --analyses freq,sentiment,topics --topics 5

# Full run with AI qualitative coding
python scripts/analyze.py --file data.txt --lang en --analyses all \
    --rq "What barriers affect adoption?" --out results.json
```

Supports: `--lang en | fr | es | pt | de | nl | it | ar` — bundled stopwords, no download needed.

See `references/text-analysis.md` for the full guide, codebook format, and reporting template.

---

### 🧠 Neurodivergent-Friendly Mode (§9)

Automatically activated when the user mentions any ND profile or signals cognitive overload. Cross-cutting — applies to every section.

| Profile | Key adaptations |
|---------|----------------|
| **ADHD / ADD** | Micro-first-steps · max 5 micro-steps per task · hyperfocus handling · Pomodoro prompts · dopamine progress labels (✅ Step 2/5) · body-doubling · rejection-sensitivity framing |
| **Autism / ASD** | Zero ambiguity · structure announced before execution · all questions as closed multiple-choice · explicit transitions · literal language · special interests as strength |
| **Dyslexia** | Max 12 words per sentence · bold single key term per bullet · "short version first, say 'expand'" · TTS-friendly rhythm · no "as mentioned above" |
| **Dyscalculia** | Every number paired with plain-language meaning · visual metaphors for statistics · run-first explain-second |
| **Dyspraxia** | Brain-dump → structure workflow · sentence starters · think / dictate / structure / edit in separate passes |
| **Twice-exceptional** | Never condescend on areas of strength · acknowledge the output gap without pity |

**Universal baseline** (applied proactively, even without explicit ND mention):
- Every response starts with 📍 state recap
- Max 3 points visible at once
- One question per message
- Ends with explicit next action or yes/no checkpoint
- Decision Log at each stage end

See `references/neurodivergent-mode.md` for full profile guides and output templates.

---

### 🌍 Multilingual (§ML)

Language is detected from the first message. No question asked. All outputs — tables, templates, cold emails, questionnaires, ND recaps — rendered in the user's language.

**Supported languages:** English · Français · العربية · Español · Português · Deutsch · Nederlands · Italiano · + graceful fallback for others

Language-specific resources included:

| Language | Academic databases | PhD portals |
|----------|--------------------|------------|
| French | HAL, Cairn, Persée, SUDOC | ADUM, ABG, theses.fr |
| Arabic | Shamaa, ArabiXiv, ASJP | By country (Morocco, Algeria, Egypt…) |
| Spanish | Dialnet, Redalyc, SciELO | TESEO, CONICET, Concytec |
| Portuguese | SciELO, BDTD, RCAAP | CAPES, FCT |
| German | BASE, DBLP, DNB | academics.de, DAAD |
| Other EU | NARCIS, OA CRUI… | academictransfer.com, jobs.ac.uk… |

Mid-conversation language switching: followed immediately, no confirmation asked.
Code-switching (mixing two languages): mirrored, never corrected.

See `references/multilingual.md` for the full portal directory by region.

---

## File Structure

```
neurodivergent-phd-research-assistant/
├── SKILL.md                          Main skill (538 lines)
├── scripts/
│   └── analyze.py                    NLP + qualitative analysis engine
└── references/
    ├── research-design.md            Full §7 methodology guide
    ├── text-analysis.md              Full §8 NVivo-style analysis guide
    ├── find-phd-france.md            France: theses.fr, ADUM, ABG, candidature
    ├── neurodivergent-mode.md        ND profiles, templates, checklists
    └── multilingual.md              8 languages, portals by region
```

---

## Installation

Drop the `.skill` file into your Claude skills folder, or unzip and install the directory manually according to your Claude environment's skill loading instructions.

---

## MCP Connections Required

| MCP | Used for |
|-----|---------|
| **Consensus** | Peer-reviewed literature search (§2, §6.3) |
| **Indeed** | PhD/doctoral position search (§6.2) |

---

## Dependencies (for `scripts/analyze.py`)

```
scikit-learn
pandas
numpy
textblob
```

Install with:
```bash
pip install scikit-learn pandas numpy textblob
```

No NLTK downloads required — all stopwords are bundled.

---

## License

MIT
