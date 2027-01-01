# DAK Anthem — Device Profile Invariants v1

**Owner:** Kaskad contributes exact definitions, invariants and reproducible counterexamples. DAK remains the authoritative owner of device-profile admission.

## Domains

Let P be a device profile, B the observed board identity, A the declared CPU architecture, C the device class, Q the set of qualification checks and I an installable image.

## Invariants

1. Exact identity: Supported(P) implies that vendor, model, codename, board revision, SoC model and SoC revision are all present and match B exactly.
2. Orthogonal target axes: A and C are independently specified. A tablet is not inferred from ARM64, and ARM64 is not inferred from a phone label.
3. Qualification: Supported(P) implies every mandatory subsystem check in Q is pass and is bound to the same profile revision.
4. Image binding: Installable(I,P) implies image architecture equals P architecture, image profile ID equals P ID, the signed manifest digest matches the inspected image, and the signer is trusted.
5. No universal fallback: If no exact profile matches B, then Installable(I,B) is false.
6. Update safety: An update is admissible only when its signature is verified, its target profile matches the running device and its rollback index is not below the stored floor.
7. Evidence monotonicity: A missing or unknown check cannot increase a profile's support state.

## Counterexample set

Reject a profile that uses a family wildcard, omits SoC revision, changes device class while retaining the old evidence, or reuses a qualification receipt from a different board revision. Reject an image that has a valid signature but targets another profile.

These are admission invariants, not performance predictions. Kaskad does not certify hardware or alter DAK's registry.
