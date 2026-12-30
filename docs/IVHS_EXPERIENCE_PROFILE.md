# Kaskad — IVHS Experience Profile

**Product role:** mathematical research corpus, K3 positional system and reproducible evidence tools.  
**Shared authority:** [IVHS Design System 2027](https://github.com/Ivan-VHS/Reaper/blob/chore/ivhs-experience-system-2026-12/docs/IVHS_DESIGN_SYSTEM_2027.md).

## Experience direction

**Research Editorial.** Apply the common layout and interaction grammar, but let long-form mathematics read like a modern research publication: generous line length, calm light reading surfaces when helpful, clear section hierarchy and impeccable formula rendering.

## Local rules

- Never alter mathematical notation, coefficient order, assumptions or formula meaning for visual consistency.
- Distinguish definitions, assumptions, claims, proof obligations, counterexamples, computational checks and publication text using explicit labels.
- Color never implies that a theorem is proved, a claim is accepted or computational evidence is exhaustive.
- Use a dedicated math-capable serif or the existing formula renderer for expressions; use a readable sans-serif for UI and monospace for code, IDs and reproducible inputs.
- Keep source records and computational evidence traceable from the reader-facing publication.
- Preserve the exact K3 radix and representation rules; visual separators are not mathematical operators.

## Primary composition

Editorial reading column with a restrained navigation rail, optional contents/proof inspector and clearly separated evidence tables or computational traces. Reading mode may be light even when the application shell is dark.

## Do not

Do not beautify away proof obligations, replace mathematical symbols, conflate native utility output with proof status, or claim a finite computation proves a general theorem.
