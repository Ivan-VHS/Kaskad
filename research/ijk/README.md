# IJK research track

**Model:** IJK Interaction–Power–Constraint (IJK-IPC)  
**Version:** 0.1.0  
**Reference date:** 2026-12-25  
**Status:** formal algebraic model candidate; empirical validation not performed.

## Canonical document

Read [IJK — coupled interaction, power-response and constraint model](../../docs/IJK_INTERACTION_POWER_CONSTRAINT_MODEL_V1.md).

## Track contents

- The canonical document records the normalized equations, assumptions, theorem proofs, exact reference example, dimensional obligations, preliminary literature comparison and an empirical validation protocol.
- [CLAIM_REGISTRY.v1.json](CLAIM_REGISTRY.v1.json) is the machine-readable register of definitions, proved conditional claims, the exact example and open research obligations.

## Canonical equations

\[
I=i(pP-YT+OG),\qquad
J=O+CP^L,\qquad
K=o\quad(H\ne0).
\]

The third equation is the reduced form of the supplied \(K-o=0/H\) expression under \(H\ne0\).

## Evidence boundary

The algebraic consequences are proved relative to the declared interpretation and assumptions. The exact reference case is a hand-checked arithmetic fixture, not an empirical observation. The interaction-product and shifted-power forms have known counterparts in regression and nonlinear modelling. Novelty of the combined construction is not established. Do not describe IJK as an experimentally confirmed theory or as a new law of nature.

## Next research gates

1. Confirm the intended parsing of the original symbols.
2. Assign a concrete domain, operational measurements and units.
3. Analyse parameter identifiability and preregister a suitable experiment.
4. Compare against baseline models on held-out data.
5. Obtain independent mathematical review and empirical replication.

No DOI, arXiv identifier, journal acceptance or external recognition is claimed.
