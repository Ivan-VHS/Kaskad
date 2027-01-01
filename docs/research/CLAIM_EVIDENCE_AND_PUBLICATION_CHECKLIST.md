> **Authority:** This is a subordinate research workflow specification. Portfolio priority and task status are controlled by KAS-001 through KAS-006 in the sovereign roadmap.

# Claim Evidence and Publication Checklist

**Date:** 2026-12-28  
**Branch:** `maintenance/plan-wave-1-20261228`  
**Scope:** Scientific claim integrity and reproducible exact computation.

## Ownership boundaries

Kaskad owns its research corpus, K3 notation/arithmetic, claim registry, proof material, counterexamples and computational evidence. DIND may import read-only evidence references; it must not reinterpret research status or treat finite computation as proof.

## Wave 1 acceptance

- [ ] Validate stable claim identifiers and all assumption/claim/proof/counterexample references.
- [ ] Reject orphan references and unknown claim states during publication.
- [ ] Run canonical K3 reference vectors at radix, carry and boundary cases.
- [ ] Record input digest, algorithm/version, parameters, environment and output digest for computational experiments.
- [ ] Distinguish conjecture, estimate, finite observation and proven theorem in reader-facing and machine-readable exports.
- [ ] Check internal links, assets, search/navigation and offline site generation.

## Existing verification

```sh
python -m pip install -e ".[test]"
PYTHONPATH=src python -m compileall -q src tests
PYTHONPATH=src python -m unittest discover -s tests -v
```

A successful finite computation can support an observation or disprove a conjecture; it does not automatically establish a mathematical proof.
