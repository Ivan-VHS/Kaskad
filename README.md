# Kaskad: Vyunenko Theory K3 Research Corpus

> **Shared style canon:** [Ivan-VHS / Infernal Systems](IVAN_VHS_STYLE_MANIFESTO.md) · [AI context](SYSTEM_CONTEXT.prompt)


> A mathematical research repository and exact reference implementation for finite base-1000 cascade numbers, their algebraic operations and related computational models.

**English** · [Українська](README.uk.md) · [Русский](README.ru.md) · [简体中文](README.zh-CN.md)

## Research subject

Kaskad develops and documents the Vyunenko Theory K3. Its base positional object is a finite sequence of integer coefficients over the radix:

\[
B = 1000 = 10^3,\qquad N = \sum_{i=0}^{m} a_i B^i.
\]

The symbol 'k' separates adjacent thousand-based positional groups. It is a group separator, not a multiplication sign.

## Repository contents

- A formal research corpus with definitions, assumptions, claims and proof obligations.
- Exact finite arithmetic and a Python reference implementation.
- Algebraic, number-theoretic, combinatorial, probabilistic and topological extensions.
- Native C11/C++ components and research workbench tools.
- Reproducible computational experiments, tests, examples and citation metadata.

## Evidence and mathematical status

The repository distinguishes definitions, conjectures, proposed statements, proofs, reviewed results and computational evidence. A passing test or finite calculation supports only the tested domain; it does not by itself prove an unrestricted mathematical theorem. Research claims should be evaluated from their stated assumptions and proof material.

## Quick start

Requirements: Python 3.11 or newer.

~~~bash
python -m pip install -e ".[test]"
python -m pytest
~~~

## Native components

The repository also contains CMake-based native components. Requirements: CMake 3.16 or newer and C/C++ toolchains suitable for the configured targets.

~~~bash
cmake -S . -B build -DCMAKE_BUILD_TYPE=Release
cmake --build build --parallel
ctest --test-dir build --output-on-failure
~~~

## Documentation and citations

- [Vyunenko Theory K3](docs/VYUNENKO_THEORY.md)
- [Documentation index](docs/README.md)
- [Citation metadata](CITATION.cff) and [BibTeX](CITATION.bib)
- [Authorship and provenance](AUTHORS.md)

## Contributing and license

See [CONTRIBUTING.md](CONTRIBUTING.md) and [LICENSE](LICENSE). Preserve the distinction between original research, established mathematical results, cited material and computational illustrations.


## Market, enterprise and growth strategy

See the [2027 market positioning, enterprise packaging, SaaS fit, SEO and 90-day growth plan](docs/GROWTH_VISIBILITY_PLAYBOOK_2026.md). It distinguishes current capabilities from commercial roadmap items and defines measurable adoption goals.


## Product site and market operations

- **Public product page source:** [product-site/index.html](product-site/index.html)
- **Quick start, team evaluation and alternatives:** [product-site/guides/](product-site/guides/)
- **Market, demo and enterprise runbook:** [marketing/GO_TO_MARKET_SYSTEM.md](marketing/GO_TO_MARKET_SYSTEM.md)
- **Privacy-safe CRM import template:** [marketing/crm/lead-import-template.csv](marketing/crm/lead-import-template.csv)
- **Search and growth strategy:** [docs/GROWTH_VISIBILITY_PLAYBOOK_2026.md](docs/GROWTH_VISIBILITY_PLAYBOOK_2026.md)

The product site is a static source in this repository. Its quality workflow checks titles, descriptions, headings, structured data, local links and accessibility basics. After this change is merged, enable **Settings → Pages → Build and deployment → Source: GitHub Actions** to publish it. Verify the generated Pages URL before adding canonical URLs, a sitemap or a custom domain. The CRM template contains pseudonymous IDs only; keep contact data in an approved CRM, not in Git.
