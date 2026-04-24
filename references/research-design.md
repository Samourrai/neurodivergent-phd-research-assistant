# Research Design Reference

Full methodology guide for §7 of the PhD Research Assistant skill.
Called when the user needs help designing their study, choosing between
qualitative/quantitative approaches, building questionnaires, or planning
data analysis.

## §7 — Research Design

**Goal**: help the researcher choose and operationalize the right methodology
for their research question — from paradigm selection to data collection
instruments and analysis plan.

Trigger this stage when the user asks: "how should I design my study",
"qualitative or quantitative?", "how do I build a questionnaire", "what
statistical test should I use", "how do I analyze my data", "mixed methods",
"case study", "applied research design".

---

### 7.1 Paradigm Selection

First, clarify the epistemological stance implied by the research question
(from §1). Ask one question at a time:

1. Is the goal to **measure / test / generalize** (positivist) or to
   **understand / interpret / explore** (interpretivist)?
2. Is there a **theory to test** (deductive) or patterns to **build theory from**
   (inductive / abductive)?
3. What is the **unit of analysis**? (individual, organization, text, event…)

Output a positioning card:
```
PARADIGM:      [Positivist / Interpretivist / Critical / Pragmatist]
APPROACH:      [Deductive / Inductive / Abductive]
STRATEGY:      [see §7.2]
TIME HORIZON:  [Cross-sectional / Longitudinal]
UNIT OF ANALYSIS: [...]
```

---

### 7.2 Strategy Selection

| Strategy | When to use | Typical output |
|----------|-------------|----------------|
| **Experiment** | Causal claims, controlled conditions | Effect size, p-value |
| **Survey** | Large-N, generalization, attitudes | Descriptive stats, regression |
| **Case study** | "How / why" in context, small-N | Thick description, theory |
| **Ethnography** | Social processes, immersive | Narrative, grounded theory |
| **Action research** | Applied, practitioner co-design | Intervention + reflection |
| **Systematic review** | Synthesize existing evidence | Meta-analysis, narrative |
| **Mixed methods** | Explain quantitative with qualitative | Sequential / concurrent |

Recommend 1–2 strategies with justification tied to the research question.
Flag trade-offs explicitly (generalizability vs. depth, cost vs. richness).

---

### 7.3 Quantitative Design

Activate when strategy = experiment, survey, or any measurement-based approach.

#### Sampling
- **Population**: define precisely
- **Sampling method**: random / stratified / purposive / snowball — justify
- **Sample size**: use power analysis rule of thumb:
  - Regression: N ≥ 50 + 8 × (number of predictors)
  - ANOVA: G*Power formula (effect size f = 0.25, α = .05, power = .80)
  - Survey: online calculators based on population size + margin of error
- **Recruitment plan**: where and how to reach participants

#### Measures
For each construct, specify:
```
CONSTRUCT: [name]
OPERATIONALIZATION: [how it's measured]
SCALE / INSTRUMENT: [existing validated scale or new item set]
LEVEL OF MEASUREMENT: [nominal / ordinal / interval / ratio]
SOURCE: [validated reference or justification for new scale]
```

Always prefer **validated, published scales** over home-made items.
Use Consensus to find validation studies for candidate instruments.

#### Statistical Analysis Plan
Recommend tests matched to data type and design:

| Goal | Data type | Recommended test |
|------|-----------|-----------------|
| Compare 2 groups | Continuous | t-test / Mann-Whitney |
| Compare 3+ groups | Continuous | ANOVA / Kruskal-Wallis |
| Predict outcome | Continuous | Linear regression |
| Predict binary outcome | Binary | Logistic regression |
| Explore structure | Continuous | PCA / Factor Analysis |
| Test fit of a model | Latent | SEM / CFA |
| Temporal trends | Panel | Mixed-effects / fixed-effects |
| Text / categories | Nominal | Chi-square / content analysis |

Specify for each test: assumptions to check, software recommendation
(R, Python/statsmodels, SPSS, JASP), and reporting standard (APA 7).

---

### 7.4 Qualitative Design

Activate when strategy = case study, ethnography, interview-based, or
grounded theory.

#### Sampling
- **Purposive sampling**: select cases that are information-rich for the question
- **Saturation criterion**: stop when new data yields no new themes
  (typically 12–20 interviews for homogeneous populations)
- **Cases**: justify selection — extreme, typical, deviant, or theoretical

#### Data Collection Instruments

**Semi-structured interview guide**:
Generate a complete guide with:
```
TOPIC: [Research question this guide addresses]
DURATION: [estimated 45–90 min]

Opening (warm-up, consent reminder):
  - [Question 1]

Core themes (3–5 themes max):
  Theme A — [label]
    Main question: [open, non-leading]
    Probes: [2–3 follow-up prompts]
  Theme B — ...

Closing:
  - Anything you'd like to add?
  - Who else should I speak to? (snowball)
```

**Observation grid / field notes template**:
```
Date / time / location:
Actors present:
Context (physical / social):
Events observed:
Verbatim quotes (notable):
Researcher's interpretation (separate from facts):
Questions raised:
```

#### Analysis Methods

| Method | When | Steps |
|--------|------|-------|
| **Thematic analysis** | General qualitative | Familiarize → code → theme → review → define → write |
| **Grounded theory** | Build new theory | Open → axial → selective coding |
| **Discourse analysis** | Language / power | Identify speech acts, rhetorical strategies |
| **IPA** | Lived experience | Case-by-case, idiographic patterns |
| **Content analysis** | Texts, media | Codebook → intercoder reliability (κ > 0.7) |

Specify: software (NVivo, Atlas.ti, MAXQDA, or manual), codebook structure,
and how to report trustworthiness (credibility, transferability, dependability).

---

### 7.5 Questionnaire Builder

Activate on: "help me build a questionnaire", "design a survey", "what
questions should I ask".

**Step 1 — Construct map**: list all constructs to measure (from §7.3).

**Step 2 — Item sourcing**:
- Search Consensus for validated scales: `"[construct] scale validation"`
- Prefer scales with Cronbach α > 0.7 and published in peer-reviewed journals
- For each scale: cite source, number of items, response format

**Step 3 — Questionnaire structure**:
```
SECTION 1 — Introduction & consent (mandatory)
SECTION 2 — Screening / eligibility questions
SECTION 3 — [Construct A] — [N items, scale type]
SECTION 4 — [Construct B] — [N items, scale type]
...
SECTION N — Demographics (always last)
```

**Step 4 — Item writing rules** (if creating new items):
- One idea per item — never double-barreled
- Avoid negations ("I do NOT feel…") — they confuse respondents
- Use balanced response scales (Likert 5 or 7, always with anchors labeled)
- Avoid leading language ("How much do you agree that X is important?")
- Pilot with 5 people before deployment — note confusion and time

**Step 5 — Output**: produce the full draft questionnaire, ready to paste
into Google Forms / Qualtrics / LimeSurvey, with:
- Item text
- Response format
- Reverse-coded items flagged (R)
- Source citation per scale

---

### 7.6 Data Analysis Plan

Produce a step-by-step analysis plan the researcher can follow:

```
DATA ANALYSIS PLAN — [Research question]

Step 1 — Data cleaning
  - Missing values: [listwise deletion / imputation strategy]
  - Outliers: [z-score threshold / IQR rule]
  - Recoding: [reverse-coded items, variable transformations]

Step 2 — Descriptive statistics
  - Report: mean, SD, min/max for continuous; frequencies for categorical
  - Table format: APA 7 Table style

Step 3 — Assumption checks
  - [List tests: Shapiro-Wilk, Levene, VIF, etc. matched to chosen tests]

Step 4 — Main analyses
  - [Test 1]: [variables] → [expected output]
  - [Test 2]: ...

Step 5 — Robustness checks
  - [Alternative specification / subgroup analysis / sensitivity analysis]

Step 6 — Reporting
  - Effect sizes: [Cohen's d / η² / r / OR — matched to test]
  - Confidence intervals: report 95% CI for all main results
  - Software: [R / Python / SPSS] — report version
  - Code: [archive on OSF / GitHub for reproducibility]
```

---

### 7.7 Applied Research Design

Activate when the research is **practice-oriented** (policy, intervention,
evaluation, action research, design science).

Key adaptations vs. academic research:

| Dimension | Academic | Applied |
|-----------|----------|---------|
| Validity criterion | Internal / external | Ecological / practical validity |
| Audience | Academic peers | Practitioners, policymakers |
| Output | Journal article | Report, tool, recommendation |
| Iteration | Linear | Iterative (action research cycle) |
| Co-design | Optional | Often mandatory |

**Action research cycle** (if applicable):
```
1. DIAGNOSE — identify the problem with practitioners
2. PLAN — co-design the intervention
3. ACT — implement
4. OBSERVE — collect data on effects
5. REFLECT — interpret, refine, loop back
```

**Design Science Research** (if building an artifact — system, model, tool):
- Problem relevance → Design → Demonstration → Evaluation → Communication
- Cite Hevner et al. (2004) as methodological anchor

---

### 7.8 Handoff

Once the research design is approved:
- If the study generates literature needs → return to **§2**
- If it clarifies the contribution → refine **§4** Article Proposition
- When ready to write → use **§5** Paper Structure (Methods section)
