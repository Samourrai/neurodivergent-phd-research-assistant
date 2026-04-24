# Text & Qualitative Analysis Reference

Full NVivo-style analysis guide for §8 of the PhD Research Assistant skill.
Load this file when the user asks to analyze text data, code interviews, run
NLP, build theme trees, or produce qualitative/quantitative text reports.

---

## §8.1 — Intake: What Data Do You Have?

Before running any analysis, identify:

| Dimension | Options | Impact on analysis |
|-----------|---------|-------------------|
| Data type | Interviews, surveys (open-ended), documents, field notes, social media | Segmentation strategy |
| Format | .txt, .csv, .json | Loading method in analyze.py |
| Language | EN / FR / other | Stopword list, sentiment model |
| Volume | < 20 docs (rich) vs > 100 docs (computational) | LDA vs manual coding |
| Goal | Explore (inductive) vs test themes (deductive) | Coding mode |

Ask: "Can you share your data as a .txt, .csv, or .json file?"
If CSV: ask which column contains the text.

---

## §8.2 — Running the Script

The analysis engine is at `scripts/analyze.py`. Call it via bash_tool.

### Basic usage

```bash
# Frequency + sentiment + topics (default)
python scripts/analyze.py --file data.txt --lang en

# Full NVivo-style report
python scripts/analyze.py --file interviews.csv --col response \
    --lang fr --analyses all --topics 5 \
    --rq "What are the barriers to digital transformation?" \
    --out results.json
```

### Analysis flags

| Flag | What it runs |
|------|-------------|
| `freq` | Word frequency table, bigrams/trigrams, TF-IDF keywords per document |
| `sentiment` | Polarity (−1→+1) + subjectivity (0→1) per segment via TextBlob |
| `topics` | LDA topic modeling — unsupervised theme discovery |
| `kwic` | Keyword-in-context concordance (requires `--keywords`) |
| `code` | AI-assisted qualitative coding via Claude API (requires `--rq`) |
| `matrix` | Codes × documents matrix (requires prior coding output) |
| `all` | Everything above |

### Key parameters

| Parameter | Purpose | Example |
|-----------|---------|---------|
| `--lang` | `en` or `fr` stopwords | `--lang fr` |
| `--topics` | Number of LDA topics | `--topics 6` |
| `--keywords` | KWIC trigger words | `--keywords "barrier,trust,change"` |
| `--rq` | Research question for AI coding | `--rq "Why do employees resist..."` |
| `--codebook` | JSON deductive codebook | `--codebook my_codes.json` |
| `--out` | Save full results to JSON | `--out analysis_run1.json` |

---

## §8.3 — NLP Analysis Modules (Details)

### Word Frequency
- Removes stopwords (EN: sklearn built-in; FR: bundled list)
- Outputs: word count table, top bigrams/trigrams, TF-IDF per document
- **Interpretation**: dominant words ≠ important concepts — always cross-check
  with context; high-frequency function words signal processing issues

### Sentiment Analysis
- Library: TextBlob (lexicon-based, no training data needed)
- **Polarity**: −1 (very negative) → 0 (neutral) → +1 (very positive)
- **Subjectivity**: 0 (objective/factual) → 1 (highly subjective/opinionated)
- Limitation: designed for English; French results less reliable — flag this
  in reports; recommend human validation for <−0.3 or >+0.3 segments

### LDA Topic Modeling
- Algorithm: Latent Dirichlet Allocation (sklearn)
- Each topic = probability distribution over words
- Each document = mixture of topics
- **Choosing n_topics**: start with √(N_docs), test 3–8 topics, choose the
  most interpretable (coherent labels) not the statistically "best"
- **Naming topics**: look at top 8–10 words → give the topic a human label
- **Coherence check**: if top words seem random, reduce n_topics or increase data

### KWIC — Keyword-in-Context
- Shows 8 words left/right of each keyword occurrence
- Use for: understanding how a concept is actually used, detecting polysemy,
  finding contradictions in usage across participants
- Good starting keywords: your research constructs, emergent terms from freq

---

## §8.4 — AI-Assisted Qualitative Coding (NVivo-style)

### Inductive coding (no codebook provided)
Claude reads the segments and:
1. Generates open codes (descriptive labels close to the data)
2. Groups codes into themes
3. Produces: codebook JSON + coded segments + theme tree

Output structure:
```json
{
  "codebook": {
    "RESISTANCE_TO_CHANGE": {
      "description": "Participant expresses reluctance or opposition to new processes",
      "theme": "Organizational Barriers",
      "examples": ["we've always done it this way"]
    }
  },
  "coded_segments": [
    {"id": "p3_q2", "codes": ["RESISTANCE_TO_CHANGE", "FEAR_OF_UNKNOWN"], "memo": "..."}
  ],
  "themes": {
    "Organizational Barriers": {
      "description": "...",
      "codes": ["RESISTANCE_TO_CHANGE", "LACK_OF_TRAINING"],
      "frequency": 7
    }
  }
}
```

### Deductive coding (codebook provided)
Provide a `--codebook` JSON file:
```json
{
  "SUPPORT": "Mention of support received from management or peers",
  "BARRIER": "Any obstacle mentioned to the adoption process",
  "OUTCOME": "Description of a result or consequence of the change"
}
```
Claude applies these codes to all segments and flags emerging codes not in
the original codebook.

### Coding matrix
After coding, run `--analyses matrix` to get a codes × documents table:
```
                 p1  p2  p3  p4  p5  TOTAL
RESISTANCE        1   0   1   1   0    3
LACK_TRAINING     0   1   1   0   1    3
POSITIVE_OUTCOME  1   1   0   0   1    3
```
Use this to identify: which codes co-occur, which participants are outliers,
and which themes saturate early.

---

## §8.5 — Interpreting & Reporting Results

### From NLP to qualitative insight

| NLP output | What it tells you | What it doesn't tell you |
|-----------|------------------|--------------------------|
| High-freq words | Dominant vocabulary | Meaning in context |
| Sentiment polarity | Emotional tone distribution | Why participants feel this way |
| LDA topics | Latent thematic clusters | Whether topics are meaningful |
| Coding matrix | Code distribution | Depth of each instance |

Always follow NLP findings with qualitative close-reading of flagged segments.

### Trustworthiness (qualitative validity)

| Criterion | Practice |
|-----------|---------|
| **Credibility** | Member-checking, peer debriefing, negative case analysis |
| **Transferability** | Thick description of context and participants |
| **Dependability** | Audit trail: save `--out results.json` at each step |
| **Confirmability** | Reflexivity memo: document researcher's assumptions |

For AI coding: always report that coding was AI-assisted and validated by the
researcher. Note intercoder reliability if a human coder also coded a subset
(target κ > 0.7 for deductive coding).

### Reporting template (Methods section)

> "Interviews were transcribed and imported into a custom NLP pipeline
> (Python/sklearn). Preliminary frequency and topic modeling (LDA, k=N)
> identified candidate themes. AI-assisted open coding (Claude API) generated
> an initial codebook of N codes, subsequently validated and refined by the
> researcher through close-reading of coded segments. Codes were grouped into
> M themes via a thematic mapping procedure. Inter-rater reliability was
> assessed on a 20% subsample (κ = X.XX)."

---

## §8.6 — Workflow: Step by Step

```
1. User uploads data file
   └─ bash: python analyze.py --file data.txt --analyses freq,sentiment
           → Identify dominant vocab, emotional tone distribution

2. Topic discovery
   └─ bash: python analyze.py --file data.txt --analyses topics --topics 5
           → Name topics manually, decide on n_topics

3. KWIC deep-dive on key terms
   └─ bash: python analyze.py --file data.txt --analyses kwic --keywords "..."

4. AI qualitative coding (inductive first)
   └─ bash: python analyze.py --file data.txt --analyses code \
             --rq "..." --out coding_v1.json
           → Review codebook, refine codes

5. (Optional) Deductive pass with refined codebook
   └─ bash: python analyze.py --file data.txt --analyses code \
             --rq "..." --codebook refined_codes.json --out coding_v2.json

6. Coding matrix
   └─ bash: python analyze.py --file data.txt --analyses matrix \
             --codes coding_v2.json

7. Interpret + write Methods & Results sections (→ paper-writing skill)
```

---

## §8.7 — Language Notes

**French data**: the script uses a bundled FR stopword list (no download).
Sentiment via TextBlob is less accurate for French — flag results as indicative
only and validate manually. For better FR sentiment, suggest CamemBERT or
feel-it (requires GPU) as a future enhancement.

**Multilingual**: for mixed-language corpora, run two passes with `--lang en`
and `--lang fr` on pre-split subsets.
