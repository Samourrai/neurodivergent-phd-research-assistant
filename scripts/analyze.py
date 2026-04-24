#!/usr/bin/env python3
"""
PhD Research Assistant — Text & Qualitative Analysis Engine
NVivo-style analysis using sklearn, TextBlob, and Claude API for AI coding.

Usage:
    python analyze.py --file data.txt --lang en --analyses freq,sentiment,topics,ner,kwic
    python analyze.py --file interviews.csv --col text --lang fr --analyses all
    python analyze.py --file data.txt --analyses code --codebook themes.json
    python analyze.py --file data.txt --analyses matrix --codes code_output.json

Supported analyses:
    freq        Word frequency + n-grams + TF-IDF keywords
    sentiment   Polarity + subjectivity per segment
    topics      LDA topic modeling (unsupervised)
    kwic        Keyword-in-context concordance
    code        AI-assisted qualitative coding (uses Claude API)
    matrix      Coding matrix (codes × segments)
    summary     Full NVivo-style report (all of the above)
    all         Run everything
"""

import argparse, json, re, sys, os
from collections import Counter
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer, CountVectorizer
from sklearn.decomposition import LatentDirichletAllocation
from sklearn.feature_extraction import text as sktext
from textblob import TextBlob

# ── Bundled stopwords — no network download needed ──────────────────────────
FR_STOPWORDS = set("""
a au aux avec ce ces cet cette dans de des du elle en et eu eux
il ils je la le les leur leurs lui ma mais me mes meme mon ni nos
notre nous on ou par pas pour qu que qui sa se ses si sur ta te
tes ton tu un une vos votre vous y été avoir etre fait peu plus très
bien même aussi car donc dont entre encore ainsi comme tout autre autres
quel quelle quels quelles celui celle ceux celles dont lequel laquelle
""".split())

ES_STOPWORDS = set("""
a al algo así bien como cuando de del desde donde el ella ellas ellos en
entonces entre era eres es esa esas ese eso esos esta estas este esto estos
fue gran ha hay he la las le les lo los me mi mis mucho muy nada ni no nos
o para pero por que quien se si sin su sus también tan tenía todas todos tu
tus un una uno unos ya yo
""".split())

PT_STOPWORDS = set("""
a ao aos aquela aquelas aquele aqueles aquilo as até com como da das de
dela delas dele deles depois do dos e ela elas ele eles em entre era eram
essa essas esse esses esta estas este estes eu foi foram há isso isto já
la lhe lhes lo los me meu meus minha minhas muito muitos na nas nem no nos
nos nossa nossas nosso nossos num numa o os ou para pelo pelos por qual
quando que se seu seus si sido sobre sua suas também te teu teus tinha um
uma umas uns você vocês vos
""".split())

DE_STOPWORDS = set("""
ab aber als am an auch auf aus bei bin bis da das dass dem den der des die
dies dieser dieses du durch ein eine einem einen einer eines er es für haben
hat hatte ich ihm ihn ihr ihre in ist ja kann man mich mir mit nach nicht
nun ob oder sein seine sich sie sind so über um und uns unser vom von vor
wann war was wenn wer wie wird wo wir zu zum zur
""".split())

NL_STOPWORDS = set("""
aan al alles als altijd andere ben bij daar dan dat de der deze die dit doch
doe doen door dus een elk en er even geen geweest haar had heb hebben heeft
hem hen het hier hij hoe hun huur ik in is ja je jij jullie kan kom komen
kunnen maar me meer men met mij moet moeten na naar niet nu of om ook onder
op over te toch toen tot u uit van veel via voor waar was wat we werd wie
wij wil worden ze zei zelf zijn zo
""".split())

IT_STOPWORDS = set("""
a ad al alle allo anche ancora avere aveva avevano che chi ci col come con cui
da dal dalla delle dello di dove due è ed è ella essi fare fino fu gli aveva
ha hai ho i il in invece io l la le lei lo loro ma mai me mi mia mio molto
nella nello no noi non o ogni per però più poi prima questo qui qua quello
se sei si sia siamo sono sta state stato su sua sue sui sul sulla suo they ti
tra tutte tutti tutto un una uno vi voglio
""".split())

AR_STOPWORDS = set("""
من في على إلى عن مع أو أن كان كانت هذا هذه ذلك تلك هو هي هم هن نحن أنا
أنت التي الذي الذين اللاتي ما لا إلا قد لم لن لو إذ إذا حتى بعد قبل
فوق تحت بين عند عبر خلال حول منذ رغم سوى لكن بل ثم كما أيضا جداً جدا
كل بعض كثير مثل هناك هنا عندما حيث لأن بسبب كيف متى أين
""".split())

EN_STOPWORDS = set(sktext.ENGLISH_STOP_WORDS)

STOPWORDS = {
    "en": EN_STOPWORDS,
    "fr": FR_STOPWORDS,
    "es": ES_STOPWORDS,
    "pt": PT_STOPWORDS,
    "de": DE_STOPWORDS,
    "nl": NL_STOPWORDS,
    "it": IT_STOPWORDS,
    "ar": AR_STOPWORDS,
}

SUPPORTED_LANGS = list(STOPWORDS.keys())


# ── Utilities ────────────────────────────────────────────────────────────────

def load_texts(filepath: str, col: str = None) -> list[dict]:
    """Load texts from .txt, .csv, or .json. Returns list of {id, text}."""
    p = Path(filepath)
    if p.suffix == ".csv":
        df = pd.read_csv(p)
        if col is None:
            # Auto-detect text column
            col = next((c for c in df.columns if "text" in c.lower()
                        or "content" in c.lower() or "response" in c.lower()), df.columns[0])
        id_col = next((c for c in df.columns if "id" in c.lower()
                       or "name" in c.lower() or "participant" in c.lower()), None)
        records = []
        for i, row in df.iterrows():
            rec = {"id": str(row[id_col]) if id_col else f"doc_{i+1}",
                   "text": str(row[col])}
            records.append(rec)
        return records
    elif p.suffix == ".json":
        data = json.loads(p.read_text())
        if isinstance(data, list):
            return [{"id": d.get("id", f"doc_{i+1}"), "text": d.get("text", str(d))}
                    for i, d in enumerate(data)]
        return [{"id": "doc_1", "text": str(data)}]
    else:  # plain text — split on blank lines or numbered sections
        raw = p.read_text(encoding="utf-8", errors="replace")
        segments = [s.strip() for s in re.split(r"\n{2,}", raw) if s.strip()]
        if len(segments) == 1:
            # Split into ~300-word chunks
            words = segments[0].split()
            chunks = [" ".join(words[i:i+300]) for i in range(0, len(words), 300)]
            return [{"id": f"chunk_{i+1}", "text": t} for i, t in enumerate(chunks)]
        return [{"id": f"seg_{i+1}", "text": t} for i, t in enumerate(segments)]


def clean_text(text: str, lang: str = "en") -> str:
    text = re.sub(r"http\S+", "", text)
    text = re.sub(r"[^\w\s\'-]", " ", text)
    return re.sub(r"\s+", " ", text).strip().lower()


def tokenize(text: str, lang: str = "en", min_len: int = 3) -> list[str]:
    stops = STOPWORDS.get(lang, EN_STOPWORDS)
    return [w for w in re.findall(r"\b[a-zA-ZÀ-ÿ]{3,}\b", text.lower())
            if w not in stops and len(w) >= min_len]


# ── Analysis modules ─────────────────────────────────────────────────────────

def freq_analysis(records: list[dict], lang: str = "en",
                  topn: int = 30, ngram_max: int = 3) -> dict:
    """Word frequency, bigrams/trigrams, TF-IDF keywords per document."""
    all_tokens = []
    doc_tokens = []
    for rec in records:
        toks = tokenize(rec["text"], lang)
        all_tokens.extend(toks)
        doc_tokens.append(" ".join(toks))

    # Global word frequency
    freq = Counter(all_tokens).most_common(topn)

    # N-grams (bi + tri)
    ngrams = {}
    for n in range(2, min(ngram_max + 1, 4)):
        all_text = " ".join(doc_tokens)
        tokens = all_text.split()
        ng = Counter(zip(*[tokens[i:] for i in range(n)])).most_common(20)
        ngrams[f"{n}-gram"] = [(" ".join(g), c) for g, c in ng]

    # TF-IDF top keywords per document (if >1 doc)
    tfidf_keywords = {}
    if len(doc_tokens) > 1:
        stops = list(STOPWORDS.get(lang, EN_STOPWORDS))
        vec = TfidfVectorizer(max_features=200, stop_words=stops if lang == "en" else None)
        try:
            mat = vec.fit_transform(doc_tokens)
            feat = vec.get_feature_names_out()
            for i, rec in enumerate(records):
                row = mat[i].toarray()[0]
                top_idx = row.argsort()[-8:][::-1]
                tfidf_keywords[rec["id"]] = [(feat[j], round(float(row[j]), 3))
                                              for j in top_idx if row[j] > 0]
        except Exception:
            pass

    return {"word_frequency": freq, "ngrams": ngrams, "tfidf_keywords": tfidf_keywords}


def sentiment_analysis(records: list[dict]) -> list[dict]:
    """TextBlob polarity + subjectivity per segment."""
    results = []
    for rec in records:
        blob = TextBlob(rec["text"])
        pol = blob.sentiment.polarity
        subj = blob.sentiment.subjectivity
        label = "positive" if pol > 0.1 else ("negative" if pol < -0.1 else "neutral")
        results.append({
            "id": rec["id"],
            "polarity": round(pol, 3),
            "subjectivity": round(subj, 3),
            "label": label,
            "snippet": rec["text"][:80] + ("…" if len(rec["text"]) > 80 else "")
        })
    return results


def topic_modeling(records: list[dict], lang: str = "en",
                   n_topics: int = 5, n_words: int = 10) -> dict:
    """LDA topic modeling via sklearn."""
    stops = list(STOPWORDS.get(lang, EN_STOPWORDS))
    corpus = [clean_text(r["text"], lang) for r in records]

    vec = CountVectorizer(
        max_features=500,
        stop_words=stops if lang == "en" else None,
        min_df=1,
        token_pattern=r"(?u)\b[a-zA-ZÀ-ÿ]{3,}\b"
    )
    try:
        dtm = vec.fit_transform(corpus)
        feat = vec.get_feature_names_out()
    except Exception as e:
        return {"error": str(e)}

    lda = LatentDirichletAllocation(
        n_components=n_topics, random_state=42,
        max_iter=20, learning_method="batch"
    )
    lda.fit(dtm)
    doc_topics = lda.transform(dtm)

    topics = {}
    for t_idx, topic in enumerate(lda.components_):
        top_words = [feat[i] for i in topic.argsort()[:-n_words - 1:-1]]
        topics[f"Topic_{t_idx+1}"] = top_words

    doc_assignments = []
    for i, rec in enumerate(records):
        dominant = int(np.argmax(doc_topics[i])) + 1
        doc_assignments.append({
            "id": rec["id"],
            "dominant_topic": f"Topic_{dominant}",
            "distribution": {f"Topic_{j+1}": round(float(doc_topics[i][j]), 3)
                             for j in range(n_topics)}
        })

    return {"topics": topics, "document_assignments": doc_assignments}


def kwic_analysis(records: list[dict], keywords: list[str],
                  window: int = 8) -> list[dict]:
    """Keyword-in-context concordance."""
    results = []
    for rec in records:
        tokens = rec["text"].split()
        for kw in keywords:
            for i, tok in enumerate(tokens):
                if kw.lower() in tok.lower():
                    left = " ".join(tokens[max(0, i-window):i])
                    right = " ".join(tokens[i+1:i+1+window])
                    results.append({
                        "id": rec["id"],
                        "keyword": kw,
                        "left_context": left,
                        "node": tok,
                        "right_context": right,
                    })
    return results


def ai_qualitative_coding(records: list[dict], research_question: str,
                           codebook: dict = None, lang: str = "en") -> dict:
    """
    AI-assisted qualitative coding via Claude API.
    If codebook provided: deductive coding (apply existing codes).
    If no codebook: inductive coding (generate codes from data).
    """
    try:
        import urllib.request, json as _json
    except ImportError:
        return {"error": "urllib not available"}

    mode = "deductive" if codebook else "inductive"

    if mode == "inductive":
        system = f"""You are an expert qualitative researcher performing inductive thematic analysis.
Research question: {research_question}
Language of data: {lang}

Your task: Read the text segments and generate a codebook using open coding.
For each segment, identify 1-4 codes (short descriptive labels).
Then group codes into higher-level THEMES.

Respond ONLY with valid JSON in this exact structure:
{{
  "codebook": {{
    "CODE_LABEL": {{"description": "...", "theme": "THEME_NAME", "examples": ["short quote"]}}
  }},
  "coded_segments": [
    {{"id": "seg_id", "codes": ["CODE1", "CODE2"], "memo": "brief interpretive note"}}
  ],
  "themes": {{
    "THEME_NAME": {{"description": "...", "codes": ["CODE1", "CODE2"], "frequency": 0}}
  }}
}}"""
    else:
        system = f"""You are an expert qualitative researcher performing deductive coding.
Research question: {research_question}
Language: {lang}

Provided codebook: {json.dumps(codebook, ensure_ascii=False)}

Apply the codebook codes to each segment. A segment can receive multiple codes.
Respond ONLY with valid JSON:
{{
  "coded_segments": [
    {{"id": "seg_id", "codes": ["CODE1"], "memo": "brief interpretive note", "quote": "key verbatim phrase"}}
  ],
  "code_frequencies": {{"CODE1": 0}},
  "emerging_codes": ["new code not in codebook if found"]
}}"""

    # Prepare input (truncate to avoid token limits)
    segments_text = "\n\n".join([
        f"[{r['id']}]\n{r['text'][:600]}"
        for r in records[:20]  # max 20 segments per call
    ])

    payload = {
        "model": "claude-sonnet-4-20250514",
        "max_tokens": 3000,
        "system": system,
        "messages": [{"role": "user", "content": segments_text}]
    }

    req = urllib.request.Request(
        "https://api.anthropic.com/v1/messages",
        data=json.dumps(payload).encode(),
        headers={
            "Content-Type": "application/json",
            "anthropic-version": "2023-06-01"
        },
        method="POST"
    )

    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            data = json.loads(resp.read())
            raw = data["content"][0]["text"]
            # Strip markdown fences if present
            raw = re.sub(r"```json\s*|```\s*", "", raw).strip()
            return json.loads(raw)
    except Exception as e:
        return {"error": str(e), "raw_response": str(e)}


def coding_matrix(coded_output: dict, records: list[dict]) -> pd.DataFrame:
    """Build a codes × documents matrix from AI coding output."""
    if "coded_segments" not in coded_output:
        return pd.DataFrame()
    all_codes = set()
    seg_codes = {}
    for seg in coded_output["coded_segments"]:
        seg_codes[seg["id"]] = seg.get("codes", [])
        all_codes.update(seg["codes"])

    doc_ids = [r["id"] for r in records]
    df = pd.DataFrame(0, index=sorted(all_codes), columns=doc_ids)
    for seg_id, codes in seg_codes.items():
        if seg_id in df.columns:
            for code in codes:
                if code in df.index:
                    df.loc[code, seg_id] = 1
    # Add row totals
    df["TOTAL"] = df.sum(axis=1)
    return df.sort_values("TOTAL", ascending=False)


# ── Report generator ─────────────────────────────────────────────────────────

def print_section(title: str, width: int = 60):
    print(f"\n{'='*width}")
    print(f"  {title}")
    print(f"{'='*width}")


def render_report(results: dict, records: list[dict]):
    print_section("PhD RESEARCH ASSISTANT — TEXT ANALYSIS REPORT")
    print(f"  Documents: {len(records)}  |  Total words: {sum(len(r['text'].split()) for r in records)}")

    if "freq" in results:
        print_section("WORD FREQUENCY (Top 30)")
        for word, count in results["freq"]["word_frequency"][:30]:
            bar = "█" * min(count, 40)
            print(f"  {word:<20} {count:>5}  {bar}")

        print("\n  — TOP BIGRAMS —")
        for ngram, count in results["freq"]["ngrams"].get("2-gram", [])[:15]:
            print(f"  {ngram:<30} {count:>5}")

        if results["freq"]["tfidf_keywords"]:
            print("\n  — TF-IDF KEYWORDS PER DOCUMENT —")
            for doc_id, kws in list(results["freq"]["tfidf_keywords"].items())[:5]:
                kw_str = ", ".join(f"{w}({s})" for w, s in kws[:5])
                print(f"  [{doc_id}] {kw_str}")

    if "sentiment" in results:
        print_section("SENTIMENT ANALYSIS")
        df = pd.DataFrame(results["sentiment"])
        pos = (df["label"] == "positive").sum()
        neg = (df["label"] == "negative").sum()
        neu = (df["label"] == "neutral").sum()
        print(f"  Positive: {pos} ({pos/len(df)*100:.0f}%)  "
              f"Negative: {neg} ({neg/len(df)*100:.0f}%)  "
              f"Neutral: {neu} ({neu/len(df)*100:.0f}%)")
        print(f"  Mean polarity: {df['polarity'].mean():.3f}  "
              f"Mean subjectivity: {df['subjectivity'].mean():.3f}")
        print("\n  Per-segment breakdown:")
        for _, row in df.iterrows():
            icon = "✅" if row["label"] == "positive" else ("⚠️" if row["label"] == "negative" else "➖")
            print(f"  {icon} [{row['id']}] pol={row['polarity']:+.2f} "
                  f"subj={row['subjectivity']:.2f}  \"{row['snippet']}\"")

    if "topics" in results:
        print_section("TOPIC MODELING (LDA)")
        for topic, words in results["topics"]["topics"].items():
            print(f"  {topic}: {', '.join(words)}")
        print("\n  Document → dominant topic:")
        for d in results["topics"]["document_assignments"][:10]:
            print(f"  [{d['id']}] → {d['dominant_topic']}")

    if "kwic" in results and results["kwic"]:
        print_section("KEYWORD-IN-CONTEXT (KWIC)")
        for entry in results["kwic"][:20]:
            print(f"  [{entry['id']}] …{entry['left_context']} "
                  f"[{entry['node'].upper()}] {entry['right_context']}…")

    if "coding" in results:
        print_section("QUALITATIVE CODING (AI-ASSISTED)")
        coding = results["coding"]
        if "error" in coding:
            print(f"  ⚠️  Error: {coding['error']}")
        else:
            if "themes" in coding:
                print("  — THEMES —")
                for theme, info in coding["themes"].items():
                    codes = ", ".join(info.get("codes", []))
                    print(f"  📌 {theme}: {info.get('description','')}")
                    print(f"     Codes: {codes}")
            if "codebook" in coding:
                print("\n  — CODEBOOK —")
                for code, info in list(coding["codebook"].items())[:15]:
                    print(f"  [{code}] ({info.get('theme','')}) — {info.get('description','')}")
            print("\n  — CODED SEGMENTS (sample) —")
            for seg in coding.get("coded_segments", [])[:8]:
                codes_str = ", ".join(seg.get("codes", []))
                print(f"  [{seg['id']}] {codes_str}")
                if seg.get("memo"):
                    print(f"    → {seg['memo']}")

    if "matrix" in results and not results["matrix"].empty:
        print_section("CODING MATRIX (codes × documents)")
        print(results["matrix"].to_string())


# ── CLI entry point ──────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(description="NVivo-style text analysis")
    parser.add_argument("--file",       required=True,  help="Input file (.txt/.csv/.json)")
    parser.add_argument("--col",        default=None,   help="CSV column containing text")
    parser.add_argument("--lang",       default="en",   choices=SUPPORTED_LANGS + ["auto"])
    parser.add_argument("--analyses",   default="freq,sentiment,topics",
                        help="Comma-separated: freq,sentiment,topics,kwic,code,matrix,all")
    parser.add_argument("--topics",     type=int, default=5, help="Number of LDA topics")
    parser.add_argument("--keywords",   default="",     help="Comma-separated KWIC keywords")
    parser.add_argument("--rq",         default="",
                        help="Research question (required for AI coding)")
    parser.add_argument("--codebook",   default=None,
                        help="JSON file with deductive codebook")
    parser.add_argument("--codes",      default=None,
                        help="JSON file from previous coding run (for matrix)")
    parser.add_argument("--out",        default=None,   help="Save results to JSON file")
    args = parser.parse_args()

    analyses = set(args.analyses.split(","))
    if "all" in analyses:
        analyses = {"freq", "sentiment", "topics", "kwic", "code", "matrix"}

    records = load_texts(args.file, args.col)
    print(f"Loaded {len(records)} segments from {args.file}")

    results = {}

    if "freq" in analyses:
        print("Running frequency analysis…")
        results["freq"] = freq_analysis(records, args.lang)

    if "sentiment" in analyses:
        print("Running sentiment analysis…")
        results["sentiment"] = sentiment_analysis(records)

    if "topics" in analyses:
        print(f"Running LDA topic modeling ({args.topics} topics)…")
        results["topics"] = topic_modeling(records, args.lang, args.topics)

    if "kwic" in analyses and args.keywords:
        kws = [k.strip() for k in args.keywords.split(",")]
        print(f"Running KWIC for: {kws}…")
        results["kwic"] = kwic_analysis(records, kws)

    if "code" in analyses:
        if not args.rq:
            print("⚠️  --rq (research question) required for AI coding. Skipping.")
        else:
            codebook = None
            if args.codebook:
                codebook = json.loads(Path(args.codebook).read_text())
            print("Running AI-assisted qualitative coding (Claude API)…")
            results["coding"] = ai_qualitative_coding(
                records, args.rq, codebook, args.lang)

    if "matrix" in analyses:
        coding_data = results.get("coding")
        if not coding_data and args.codes:
            coding_data = json.loads(Path(args.codes).read_text())
        if coding_data:
            results["matrix"] = coding_matrix(coding_data, records)
        else:
            print("⚠️  Matrix requires coding output. Run with --analyses code first.")

    # Output
    render_report(results, records)

    if args.out:
        # Serialize (convert DataFrame to dict)
        out = {k: (v.to_dict() if isinstance(v, pd.DataFrame) else v)
               for k, v in results.items()}
        Path(args.out).write_text(json.dumps(out, ensure_ascii=False, indent=2))
        print(f"\n✅ Results saved to {args.out}")


if __name__ == "__main__":
    main()
