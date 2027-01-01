# Kaskad — research visibility, public trust and measurement

**Scope:** make the research corpus discoverable and understandable without overstating mathematical status or claiming that SEO metrics establish research validity.

## Research identity
A mathematical research corpus centered on Vyunenko Theory and the K3 positional system, with definitions, assumptions, proof boundaries and computational evidence kept distinct.

**Audience:** mathematical researchers, formal-methods developers, computational experimenters and readers evaluating the research corpus.

**Search intent:** understand the K3 positional system, navigate definitions and axioms, inspect proof status, reproduce computational evidence and distinguish conjecture from established results.

**Topic cluster:** K3 positional system; Vyunenko Theory; mathematical research corpus; formal definitions and proofs; computational mathematical evidence.

**Epistemic guardrail:** Keep definitions, axioms, conjectures, formal proofs, empirical or computational evidence and open problems clearly separated. Do not describe an unproved statement as a theorem or an exploratory result as independent validation.

## SEO and Google visibility
- Keep the research overview, README, glossary, definitions, theorem/result pages, proofs, computational evidence and open-problem register connected through stable internal links.
- Use precise titles and descriptions: name the mathematical object, the result type and the scope. Avoid broad claims such as “solves” or “proves” unless the linked work actually establishes them.
- Give every long-form document a clear abstract, prerequisites, notation, definitions and status label. Use semantic headings, one page-level H1 and descriptive cross-references.
- Distinguish original research, explanatory notes, computational experiments, conjectures and independently established results. Link a computational artifact to its input, method, version and limitations.
- Add social previews only when they summarize the visible document. Structured data should describe the website/document and not claim peer review, journal publication or academic affiliation unless verified.
- Canonical URLs and sitemap must wait until the publication domain and path are confirmed. Verify the site in Google Search Console and review indexed URLs, queries, impressions, clicks and CTR.
- Do not create doorway pages for equations or keywords. Prefer a small number of substantial, navigable research pages.

## Search bots and research corpus boundaries
Public abstracts, definitions, proof documents and reproducibility instructions may be indexed. Private drafts, unpublished personal correspondence, raw datasets with access restrictions, credentials, CI logs and internal research notes should not be exposed. Use page-level `noindex` on internal preview areas. `robots.txt` is not a substitute for access control or noindex. Ensure equation renderers and supporting CSS/JS remain available to crawlers on public pages.

## AMP
AMP is not required for a research corpus. Keep mathematical notation, references, interactive visualizations and downloadable evidence on the canonical site. AMP may be considered for a future editorial summary only when it preserves the full explanatory content and canonical relationship; AMP itself does not confer a ranking boost.

## SERM — credibility and corrections
Use versioned documents, Git history, issue discussions, corrections and reproducibility reports as the public accountability trail. When challenged, respond with the exact statement, definition, assumptions, proof status and evidence link. Correct errors visibly and preserve previous revisions with context. Never create fake citations, reviews, endorsements or claims of external validation.

## SMM — research communication
Distribute short, accurate explainers that link back to the full formal treatment. A post can introduce a definition, visualize one positional-system example, explain an assumption or show a reproducible computation. Label exploratory work as exploratory. Use UTM parameters for distribution measurement, not for judging truth or proof quality. Avoid mass posting or manufactured engagement.

## CRM and interested-reader lifecycle
Do not gate open research unnecessarily. Collect contact details only for explicit opt-in updates, workshops or collaboration requests. Keep pseudonymous audience IDs in the workbook; any direct contact data belongs in an approved CRM with consent, purpose, access control and retention rules. Lifecycle: reader → opted-in subscriber → engaged researcher → collaborator / contributor / sponsor.

## ROI and meaningful KPIs
Separate research quality from communication performance. Useful indicators include qualified reading, completion of reproducibility steps, references from relevant scholarly/technical sources, correction turnaround, contributor participation and workshop conversion.
- CTR = clicks / impressions.
- Engagement rate = meaningful engagements / reach.
- Lead rate = opted-in subscribers / relevant sessions.
- CAC = attributable outreach cost / new paying participants or customers, where applicable.
- ROI = (attributed gross profit − attributable campaign cost) / attributable campaign cost.
Do not monetize proof status or treat citations, page views or shares as validation. Define attribution and use ROI only when a real financial outcome exists.

## Google Sheets workbook
Copy `growth/google_sheets_dashboard.gs` into **Extensions → Apps Script** in a new Google Sheet and run `setupGrowthWorkbook()`. It creates Campaigns, CRM, Reputation, Content and Dashboard tabs with CTR, lead-rate, CAC, ROAS and gross-profit ROI formulas. It only accesses the active spreadsheet. Use UTM tags consistently; keep private correspondence, unpublished personal data and credentials out of the sheet.

## Audit and rollout
Run `python growth/search_visibility_audit.py` from the repository root, using `--strict` in release checks.

1. Review all public research summaries for precise proof/evidence labels.
2. Publish one navigable overview and one reproducibility walkthrough.
3. Confirm domain, canonical policy, sitemap and Search Console.
4. Share a concise explainer linking to its exact research source.
5. Review search discovery, reader questions and reproducibility feedback separately from research validity.

**Primary conversion:** A reader navigates from the research overview to a precise definition or result, inspects its proof/evidence status and can reproduce the linked computation.


## 2027 research positioning, institutional offer and competitive plan

### Market position
Position Kaskad as a **formal research corpus and exact reference implementation for the finite base-1000 positional system K3**. Do not position it as a replacement for general-purpose computer algebra systems. The unique asset is a clearly defined numeric representation, exact finite operations, research provenance and reproducible computational experiments.

**Primary audience:** computational mathematicians, number-theory researchers, mathematical software developers, university instructors and research groups evaluating alternative positional representations.

### Competitive frame
The adjacent ecosystem includes SageMath, Mathematica, Maple and SymPy. These systems provide broad symbolic, numerical and algebraic environments. Kaskad should complement them through a precise K3 representation and reference library, with import/export examples and independently reviewable claims. It should not claim broader symbolic coverage or superior general-purpose mathematics. References: [SageMath](https://www.sagemath.org/), [Maple](https://www.maplesoft.com/products/Maple/), [MATLAB Symbolic Math Toolbox](https://www.mathworks.com/products/symbolic.html), [SymPy](https://www.sympy.org/).

### Institutional and enterprise offer
- **Open Research:** public definitions, finite arithmetic, reference implementation, examples and citation metadata.
- **Research Partner:** sponsored implementation studies, reproducibility packages, teaching material and custom computational experiments.
- **Institutional Support (future):** maintained research releases, reviewed integration adapters, long-term reproducibility snapshots and training for laboratories or university courses.

Do not sell a theorem as proven when the repository records only a conjecture or finite computational evidence. Research review, authorship and external validation must be explicit.

### SaaS fit and revenue model
Kaskad is not naturally a recurring SaaS application. Keep the mathematical corpus and reference implementation openly inspectable. Potential revenue paths are sponsored research, institutional training, custom integration and paid support. A hosted notebook or computation service may be explored only if researchers demonstrate demand and the service can preserve exact arithmetic, reproducible environments and downloadable provenance.

### SEO and scholarly discovery
Create a canonical pillar page for the K3 finite base-1000 positional system, with separate pages for the representation, arithmetic operations, examples, algebraic extensions, computational evidence and open proof obligations. Target phrases: base-1000 positional number system, finite positional arithmetic, K3 number representation, exact integer arithmetic, computational number theory. Add stable citation metadata, versioned research releases, clear authorship and links from every claim to its assumptions and evidence. Avoid keyword stuffing and broad claims such as “new universal mathematics”.

### Market activity: first 90 days
1. **Days 1–30:** publish an accessible introduction, a notation guide and a set of exact worked examples that can be reproduced with the reference implementation.
2. **Days 31–60:** publish a technical note with explicit definitions and proof obligations; invite independent review from computational mathematics communities and relevant university groups.
3. **Days 61–90:** release a versioned research snapshot, add reproducibility scripts and host a recorded seminar or technical walkthrough if an external research partner is secured.

### Growth scorecard
Track citations, independent reproductions, external technical reviews, reproducible experiment runs, issue quality, course/research-group evaluations and contributor expertise. Measure scholarly use separately from GitHub stars, traffic or any future revenue.

### Proof gates
Every proposition must be labeled as definition, conjecture, proposed claim, proof, reviewed result or computational evidence. Tests support only their tested finite domain; SEO performance or usage does not validate mathematical truth.