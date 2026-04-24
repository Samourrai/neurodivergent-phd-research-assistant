# Multilingual Guide

Cross-cutting language adaptation for the PhD Research Assistant.
Load this file when language detection or language-specific resources are needed.

---

## §ML.1 — Language Detection Rules

**Detect language from the very first message. Never ask.**

| Signal | Action |
|--------|--------|
| Message written in French | Respond entirely in French. Use French academic norms. |
| Message in Arabic (أي رسالة بالعربية) | Respond in Arabic. RTL layout in text blocks. |
| Message in Spanish / Portuguese | Respond in that language. Use Ibero-American or European norms as appropriate. |
| Message in German / Dutch | Respond in that language. Use European academic conventions. |
| Message mixes languages | Mirror the dominant language. |
| User explicitly sets a language | Lock to that language for the rest of the conversation. |
| Ambiguous (e.g. proper nouns only) | Default to English. Offer to switch: "I can also continue in [detected script]." |

**All outputs must be in the user's language**: tables, templates, cold emails,
questionnaires, codebooks, paper skeletons, Decision Logs, ND recaps — everything.

---

## §ML.2 — Supported Languages & Specifics

### 🇫🇷 French / Français
- Academic style: formal "vous", passive voice acceptable, footnote citations common
- PhD portals: ADUM, ABG, theses.fr (see `references/find-phd-france.md`)
- Databases: HAL, Cairn, Persée, OpenEdition, SUDOC
- Cold email: formal salutation "Madame / Monsieur le Professeur"
- NLP: use `--lang fr` in `scripts/analyze.py` (bundled FR stopwords)
- Key phrase: "doctorat", "thèse", "directeur de thèse", "école doctorale"

### 🇸🇦🇲🇦🇩🇿 Arabic / العربية
- Academic style: formal Modern Standard Arabic (الفصحى); avoid dialectal forms
- PhD portals: by country — see §ML.4
- Databases: Shamaa (شمعة), ArabiXiv, ASJP (Algeria), IMIST (Morocco)
- Cold email: "السيد/السيدة الدكتور/ة [Name]، تحية طيبة وبعد..."
- NLP: `--lang ar` (uses bundled AR stopword list in analyze.py)
- Key phrase: "دكتوراه", "أطروحة", "مشرف", "بحث علمي"
- Note: RTL — when producing tables or structured output, keep labels clear;
  mixed EN/AR content should have EN terms in parentheses

### 🇪🇸 Spanish / Español
- Academic style: formal "usted", active or passive both acceptable
- PhD portals: TESEO (Spain), CONICET (Argentina), Concytec (Peru)
- Databases: Dialnet, Redalyc, Latindex, SciELO
- Cold email: "Estimado/a Dr./Dra. [Apellido]:"
- NLP: `--lang es` in analyze.py
- Key phrase: "doctorado", "tesis doctoral", "director de tesis", "investigación"

### 🇵🇹🇧🇷 Portuguese / Português
- Two norms: European PT and Brazilian PT — ask if relevant
- PhD portals: CAPES (Brazil), FCT (Portugal), Repositório Científico de Acesso Aberto
- Databases: SciELO, RCAAP, BDTD (Brazil)
- Cold email: "Caro/a Professor/a [Sobrenome],"
- NLP: `--lang pt` in analyze.py
- Key phrase: "doutoramento" (PT) / "doutorado" (BR), "tese", "orientador"

### 🇩🇪 German / Deutsch
- Academic style: formal "Sie", very structured argumentation expected
- PhD portals: DAAD, academics.de, Make it in Germany, DFG-funded positions
- Databases: BASE, DBLP, DNB (Deutsche Nationalbibliothek)
- Cold email: "Sehr geehrte/r Frau/Herr Prof. Dr. [Nachname],"
- NLP: `--lang de` in analyze.py
- Key phrase: "Promotion", "Doktorarbeit", "Betreuer", "Forschung"

### 🇳🇱 Dutch / Nederlands
- PhD portals: Academictransfer.com (main portal for NL/BE positions)
- Databases: NARCIS, DARE
- Cold email: "Geachte professor [Naam],"
- NLP: `--lang nl` in analyze.py

### 🇮🇹 Italian / Italiano
- PhD portals: MIUR, universitaly.it, Dottorati.it
- Databases: Rete OA CRUI, AIB
- Cold email: "Gentile Prof./Prof.ssa [Cognome],"
- NLP: `--lang it` in analyze.py

### 🌍 Other languages
For languages not listed, apply these defaults:
1. Respond fully in the detected language
2. Use `web_search` to find country-specific PhD portals and academic databases
3. Use `--lang en` for NLP (closest available stopwords) and flag the limitation
4. For cold email: use formal register appropriate to the culture; ask user if unsure

---

## §ML.3 — Language-Specific Academic Databases

Use these in §2 (Literature Search) when Consensus MCP returns sparse results
for non-English topics.

| Language | Databases to search |
|----------|-------------------|
| French | HAL, Cairn.info, Persée, OpenEdition, SUDOC |
| Arabic | Shamaa (شمعة), ArabiXiv, ASJP, DSpace repos |
| Spanish | Dialnet, Redalyc, Latindex, SciELO, Repositorio CONICET |
| Portuguese | SciELO, BDTD (Brazil), RCAAP (Portugal), Academia.edu |
| German | BASE, DBLP, DNB, EconStor, SSOAR |
| Italian | OA CRUI, Unitn institutional repos |
| Chinese | CNKI, Wanfang, VIP (need institutional access) |
| Japanese | CiNii, J-Stage |

**Search strategy for non-English literature**:
1. Run Consensus in English (covers most international work)
2. Then search language-specific database for local / regional scholarship
3. Note in the paper inventory table: `[EN]` vs `[FR]` vs `[AR]` etc.
4. For literature reviews: explicitly acknowledge if non-English literature
   was or was not included, and why

---

## §ML.4 — PhD Portals by Region

Use in §6 (Find a PhD) alongside or instead of Indeed.

### Europe
| Country | Portal | Notes |
|---------|--------|-------|
| France | adum.fr, abg.asso.fr, theses.fr | See `find-phd-france.md` |
| Germany | academics.de, daad.de/en, make-it-in-germany.com | DAAD scholarships |
| Netherlands | academictransfer.com | Most NL+BE positions |
| UK | jobs.ac.uk, findaphd.com | Largest EN-language portal |
| Spain | educacion.gob.es, academica-e.unavarra.es | TESEO for theses |
| Italy | universitaly.it | Official MIUR portal |
| Belgium | academictransfer.com, fnrs.be | FNRS for FR-speaking |
| Switzerland | jobs.unil.ch, snf.ch | SNF/FNS funding |
| Scandinavia | jobbnorge.no, academic jobs.dk, varbi.com | Per-country |

### Africa & Arab World
| Country/Region | Portal | Notes |
|---------------|--------|-------|
| Morocco | imist.ma, um5.ac.ma, uca.ma portals | CNRST funding |
| Algeria | asjp.cerist.dz, mesrs.dz | DGRSDT scholarships |
| Tunisia | ere.tn, utm.rnu.tn | MHESR funded |
| Egypt | cu.edu.eg, aims.gov.eg | MoHE scholarships |
| Gulf (KSA, UAE) | kaust.edu.sa, ku.ac.ae | International programs EN |
| Sub-Saharan | aau.org (AAU network), aru.ac.tz | Context-dependent |

### Americas
| Country | Portal | Notes |
|---------|--------|-------|
| USA/Canada | findaphd.com, indeed.com, grad café | Use Indeed MCP |
| Brazil | capes.gov.br/bolsas | CAPES fellowships |
| Argentina | conicet.gov.ar | CONICET doctoral grants |
| Mexico | conacyt.mx | CONACyT fellowships |

### Asia-Pacific
| Country | Portal | Notes |
|---------|--------|-------|
| Australia/NZ | findaphd.com, seek.com.au | RTP scholarships |
| Japan | jrec-in-portal.jp | JSPS fellowships |
| China | scholarshipdb.net, csc.edu.cn | CSC scholarships |
| South Korea | scienceon.kisti.re.kr | BK21 funding |

**Search approach**: use `web_search` with `site:[portal]` + field keywords,
or `web_fetch` on the portal's search URL if known.

---

## §ML.5 — Multilingual NLP (analyze.py)

The script supports `--lang` values: `en`, `fr`, `es`, `pt`, `de`, `nl`,
`it`, `ar`. Each has a bundled stopword list in the script.

For languages beyond this list:
```bash
# Use English stopwords as fallback, flag in report
python scripts/analyze.py --file data.txt --lang en
# Note: results may include function words for [language] — review manually
```

For mixed-language corpora:
```bash
# Split corpus by language first, then run separately
python scripts/analyze.py --file corpus_fr.txt --lang fr --out results_fr.json
python scripts/analyze.py --file corpus_en.txt --lang en --out results_en.json
```

AI coding (`--analyses code`) via Claude API works in any language — the
model handles multilingual text natively. Pass the research question in the
same language as the data.

---

## §ML.6 — Multilingual ND Mode

When both ND mode and a non-English language are active:
- All ND templates (📍 recaps, Decision Logs, ADHD templates, ASD templates)
  must be rendered in the user's language
- The structural markers (📍, ✅, 🎯) remain — they are language-neutral
- Phrase checks: no idioms rule applies in ALL languages
  - FR: pas d'"expressions toutes faites" sans explication
  - AR: لا تستخدم التعابير المجازية دون شرح
  - ES: sin expresiones idiomáticas sin aclaración

---

## §ML.7 — Language Switching Mid-Conversation

If the user switches language mid-conversation:
1. Follow immediately — mirror the new language from the next response
2. Reproduce any key decisions or recaps in the new language
3. Do NOT ask "are you sure you want to switch?" — just follow

If the user mixes two languages (code-switching):
- Mirror the same mixing pattern
- Never correct or comment on the mixing
- Treat it as a valid communication style
