# Kaskad — Visual Help Atlas

> A reader's map for the Kaskad mathematical research corpus and its K3 positional system.

## At a glance

Kaskad organizes mathematical models, formal arguments, computational evidence, open problems, and cross-disciplinary research. Keep definitions, conjectures, proofs, and empirical observations clearly distinguished.

## Visual reference

![Kaskad live-site screenshot](assets/screenshots/kaskad-live-site.png)

This is the committed live-site screenshot. The [evolution atlas](docs/EVOLUTION_ATLAS_2026-12-13.svg) is a separate research/structure visual.

## Research path

```mermaid
flowchart LR
  A[Research question] --> B[Definitions and assumptions]
  B --> C[Formal model]
  C --> D[Proof or counterexample]
  C --> E[Computational experiment]
  D --> F[Evidence and review]
  E --> F
  F --> G[Corpus and open problems]
```

## Quick help

1. Begin with [Documentation guide](docs/DOCUMENTATION_GUIDE.md).
2. Use [Architecture](ARCHITECTURE.md) to understand corpus organization.
3. Record assumptions and domains of validity before comparing results.
4. Separate proven statements from hypotheses, exploratory models, and numerical evidence.

## Useful links

[README](README.md) · [Documentation guide](docs/DOCUMENTATION_GUIDE.md) · [Architecture](ARCHITECTURE.md) · [Project Atlas](PROJECT_ATLAS.md) · [Support](SUPPORT.md)