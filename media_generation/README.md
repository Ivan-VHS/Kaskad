# Kaskad: research media quality lane

This lane creates clearer figures, animated finite examples, research video and narration while preserving the formal status of every claim.

## Prompt examples

```bash
python media_generation/prompt_builder.py --modality image --brief "Draw the base-1000 positional grouping using only the declared symbols and values"
python media_generation/prompt_builder.py --modality gif --brief "Animate a finite carry operation with source-derived values"
python media_generation/prompt_builder.py --modality video --brief "Explain the assumptions and proof obligations of a stated result"
python media_generation/prompt_builder.py --modality audio --brief "Narrate a research note with clear pronunciation of symbols"
python media_generation/quality_gate.py
python -m unittest discover -s tests -p 'test_media_generation*.py' -v
```

## Evidence discipline

Use deterministic typesetting for equations and exact labels. Source code or research text is the authority for each number, operator and assumption. Any visual must be traceable to the relevant definition or calculation. A finite example, generated animation or model-written narration does not prove a general theorem and must not change a claim's proof status.

The quality gate checks provenance, safe paths, hashes and available technical media metadata. Human mathematical review is required before publication.
