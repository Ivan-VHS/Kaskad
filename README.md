<!-- Kaskad README · English · top-tier repository identity v1 -->
<!-- Kaskad / editorial README identity 2027 -->
<div align="center">
<h1>Kaskad — Vyunenko Theory K3 Research Corpus</h1>
<p><strong>Finite base-1000 cascade arithmetic, formal claims and reproducible computational models.</strong></p>
<p><a href="README.md">English</a> · <a href="README.uk.md">Українська</a> · <a href="README.ru.md">Русский</a> · <a href="README.zh-CN.md">简体中文</a></p>

<img src="docs/readme-assets/identity-hero.svg" alt="Kaskad mathematical research identity" width="100%" />
</div>

## Overview

Kaskad organizes the Vyunenko Theory K3 research program into definitions, formal claims, proof obligations, reference implementations and reproducible experiments. Its Unified Cascade Theory (KASKAD-UCT) connects independently defined mathematical theories through explicit, evidence-bearing bridges without forcing distinct domains into one artificial axiom system.

## Research capabilities

- Foundations: finite base-1000 cascade numbers and their arithmetic.
- Formal structure: definitions, assumptions, theorems, proof obligations and open problems.
- Computational evidence: reference code, exact finite tests and reproducible experiments.
- Theory bridges: typed links between separate mathematical domains.
- Research library: versioned manuscripts, registries and machine-readable metadata.

## Mathematical object

```text
N = Σ(aᵢ × 1000ⁱ)

The symbol k separates adjacent thousand-based positional groups; it is a group separator, not a multiplication sign.
```

## Research workflow

State a definition → declare assumptions → record a claim → identify proof obligations → test finite cases → publish evidence and current status.

## Quick start

The Reaper CLI/runtime is required for `.rpr` research modules. CMake 3.16+ and a compatible native compiler are optional for native compute providers.

```bash
reaper src/reaper/k3_radix_arithmetic.rpr
reaper src/reaper/k3_radix_arithmetic_tests.rpr
```

## Evidence discipline

Definitions, formal proofs, finite computational tests and empirical evidence are distinct kinds of support. A passing finite test does not establish a general theorem. Claims must remain linked to their current proof status and open obligations.

## Architecture ownership

Reaper `.rpr` owns research workflows, validation and reproducible execution. Mathematical definitions, proof records and source manuscripts remain the canonical research content; optional native providers are supporting computation tools.

## Documentation

- [Unified theory and second-volume manuscript](docs/KASKAD_UNIFIED_THEORY.md)
- [Research corpus](docs/)
- [Reaper research modules](src/reaper/)
- [Tests and computational evidence](src/reaper/k3_radix_arithmetic_tests.rpr)
- [Contributing](docs/CONTRIBUTING.md)
- [License](LICENSE)

## Optional native computation

Optional native providers can be configured separately:

```bash
cmake -S . -B build -DCMAKE_BUILD_TYPE=Release
cmake --build build --parallel
ctest --test-dir build --output-on-failure
```

## Contributing and license

Contributions should preserve the distinction between definitions, conjectures, proofs and computational evidence. See [CONTRIBUTING.md](docs/CONTRIBUTING.md) and [LICENSE](LICENSE).

---

<sub>Maintained by [Ivan-VHS](https://github.com/Ivan-VHS). Mathematical claims are presented with their current proof status; finite computation is not presented as a general proof.</sub>

## Visual identity and evidence

The cover is an editorial identity asset; it is not a mathematical plot or an experimental result. Diagrams explain definitions and relationships, while computational figures must name the implementation, precision, finite domain, parameters and reproducibility seed. A finite computation can falsify a proposed claim or confirm tested cases, but it does not become a general proof merely because the output is repeatable.

<details>
<summary>Expanded engineering field guide · 2027</summary>

## Extended engineering field guide

This appendix is a maintainer reference for **Kaskad**. It expands the project-specific contract above; it does not claim that a planned feature already exists. A capability is current only when its implementation, tests and documentation agree. Treat every statement as a claim that must be traceable to code, configuration, a reproducible command or a captured result.

### How to read status

Use precise language. **Implemented** means code exists on the default branch; **verified** means the named check passed on the stated revision and environment; **experimental** means behavior or compatibility is still bounded; **planned** means no implementation claim is made. A passing host test is not proof of a freestanding target, a graphical session or a production deployment. State the exact lane that was checked.

### Architecture and ownership

Give every responsibility one primary owner. Keep policy, orchestration, domain rules, native execution, adapters and presentation separate where their trust or lifecycle differs. Public boundaries need a version, an input contract, an output contract, an error model and a compatibility rule. Cross-module calls must not quietly bypass the documented owner. When a boundary changes, update its consumer contract and its verification at the same time.

### Inputs, data and state

Treat files, network responses, user input, manifests and external tool output as untrusted until parsed and validated. Validate type, encoding, size, depth, numeric range and path semantics before performing side effects. Give persistent formats explicit versions. State transitions must be named and reviewable; describe what happens on restart, interruption, duplicate requests, partial writes and concurrent access. Prefer atomic updates and bounded recovery over silent repair.

### Failure behavior

Errors are part of the product contract. Give stable diagnostics to failures that users or automation need to recognize. Preserve the original cause, identify the affected resource and tell the operator the safe next action. Do not convert an unknown error into success, do not swallow failed cleanup, and do not retry a non-idempotent operation without a request identity or equivalent guard. A cancelled task must stop producing side effects after cancellation is acknowledged.

### Security and privacy

Use least privilege. Separate inspection from mutation, preview from execution, and a validated plan from permission to perform it. Destructive or remote actions require an explicit authorization path. Bound archives, parsers, decompression, recursion, output volume, time and memory. Never commit tokens, private keys, personal data or unredacted local paths. Logging should be useful without copying secrets or private payloads into long-lived records. Document what stays local and what crosses a process or network boundary.

### Reproducibility and evidence

A reproducible result names the source revision, build configuration, toolchain, platform, relevant inputs, parameters and command. For randomized or simulation workflows, record the seed and the clock model. For benchmarks, record the host and avoid universal rankings from one run. For release artifacts, retain checksums, manifests and provenance. A screenshot is evidence only when it is captured from a named running build and can be tied to its revision and environment; a diagram or concept render must be labelled as such.

### Performance and resource discipline

Set explicit budgets for memory, CPU, I/O, latency, startup time and retained data. Every unbounded loop, queue, cache, archive and recursive traversal needs a limit or a justified streaming strategy. Measure before optimizing, keep workloads stable, and compare like-for-like builds. Report warm-up, variance and the measurement environment. A fast microbenchmark does not prove application responsiveness, and a successful build does not prove runtime performance.

### Compatibility and integration

List the supported operating systems, architectures, compilers, runtimes and external tools. Distinguish required dependencies from optional integrations. Version contracts and define migration behavior before changing persistent formats or public interfaces. A compatibility adapter must reject unsupported inputs clearly; it must not silently reinterpret them. If a provider is optional, the core path should remain understandable and testable without it.

### Verification strategy

Use the narrowest test that can prove a claim, then add broader evidence where integration risk requires it. Unit tests check local rules; contract tests check boundaries; integration tests check real adapters; acceptance tests check user-visible outcomes; regression tests preserve previously fixed behavior. Static analysis, fuzzing, sanitizers and runtime tests answer different questions. Name each command and its scope. Never describe a partial suite as the complete project test suite.

### Interface quality and accessibility

A finished interface covers more than its default screen. Specify loading, empty, error, disabled, success, interrupted and permission-denied states. Preserve keyboard access, visible focus, readable contrast, meaningful labels, scalable layout and localization. Do not use decoration as a substitute for hierarchy. Screenshots should show a real state with enough context to understand the task; they must not hide errors, exaggerate capabilities or use fabricated telemetry.

### Release and change discipline

A release candidate needs a version, a change summary, a build recipe, tests, artifact inventory, checksums and known limitations. Keep signing separate from building; signing secrets belong only in the release environment. Record whether optional credentials or integrations were skipped. For a migration, describe the old format, the new format, the rollback path and the compatibility window. Do not label an artifact stable merely because it was uploaded.

### Review and contribution

Make changes small enough to review, but complete enough to prove. A pull request should explain the user or maintainer problem, the chosen boundary, compatibility impact, risk, tests and evidence. Update documentation with behavior changes. Keep generated files reproducible and explain their source. Remove obsolete examples only after references and consumers are migrated. Reviewers should be able to trace each important claim to a changed file or an executed check.

### Documentation and maintenance

Treat documentation as an interface. Use stable headings, working relative links, explicit prerequisites and commands that start from a stated directory. Mark platform-specific steps. Separate current behavior from proposals and historical notes. When a command fails, give the likely cause and the next diagnostic step rather than promising a universal fix. Keep the README focused on orientation; link to deeper guides for exhaustive detail.

### Visual evidence policy

Brand covers are identity artwork. Architecture illustrations are diagrams. Interface concepts are prototypes. Only a captured application frame from a real build is a screenshot. Keep these categories separate in filenames, alt text and captions. A published capture should note application version, commit, OS, rendering or media backend, sample data and capture date. Do not publish secrets, private customer data or a fabricated state.

### Maintainer hand-off

A new maintainer should be able to find the canonical entry point, run the smallest meaningful check, locate the architecture map, understand the security boundary, reproduce a reported failure and identify the next safe change. If any of these steps depends on private knowledge, add the missing explanation or a script that makes the operation repeatable. A project is not maintainable merely because its code compiles on one developer machine.

### Operating principle

Prefer explicit contracts over folklore, measurements over adjectives, evidence over confidence and recoverable behavior over hidden magic. Keep the repository honest: implemented work is described as implemented, uncertain work is labelled as uncertain, and missing evidence is recorded as missing. This field guide is a quality standard for ongoing work, not a certificate that every item is already satisfied.

### Control catalogue


#### 01. Mission and non-goals

Define the owner, accepted inputs, produced outputs, supported states and explicit non-goals. Keep the contract beside the implementation and link a test that checks it.

#### 02. Capability maturity

Validate untrusted input before side effects. Apply size, time, path and permission bounds; require explicit authorization for destructive or remote actions; fail closed when authority is missing.

#### 03. Source of truth

Name the observable acceptance signal and keep its test deterministic. Record the command, environment and outcome; a green unit test does not certify a different integration or release lane.

#### 04. Module ownership

Specify state transitions, idempotency, concurrency, cancellation and recovery. Never infer completion from a request being accepted; reconcile the final state with the authoritative source.

#### 05. Public API

Set a measurable budget and name the measurement environment. Avoid unbounded queues, caches and recursion; report variance and compare only equivalent builds and workloads.

#### 06. Internal API

List supported platforms, toolchains and versions. Define compatibility, migration and deprecation rules; label experimental paths separately from stable behavior.

#### 07. Data model

Define the owner, accepted inputs, produced outputs, supported states and explicit non-goals. Keep the contract beside the implementation and link a test that checks it.

#### 08. Schema versioning

Validate untrusted input before side effects. Apply size, time, path and permission bounds; require explicit authorization for destructive or remote actions; fail closed when authority is missing.

#### 09. Serialization format

Name the observable acceptance signal and keep its test deterministic. Record the command, environment and outcome; a green unit test does not certify a different integration or release lane.

#### 10. Input parsing

Specify state transitions, idempotency, concurrency, cancellation and recovery. Never infer completion from a request being accepted; reconcile the final state with the authoritative source.

#### 11. Input validation

Set a measurable budget and name the measurement environment. Avoid unbounded queues, caches and recursion; report variance and compare only equivalent builds and workloads.

#### 12. Default values

List supported platforms, toolchains and versions. Define compatibility, migration and deprecation rules; label experimental paths separately from stable behavior.

#### 13. Resource limits

Define the owner, accepted inputs, produced outputs, supported states and explicit non-goals. Keep the contract beside the implementation and link a test that checks it.

#### 14. Numeric bounds

Validate untrusted input before side effects. Apply size, time, path and permission bounds; require explicit authorization for destructive or remote actions; fail closed when authority is missing.

#### 15. Filesystem paths

Name the observable acceptance signal and keep its test deterministic. Record the command, environment and outcome; a green unit test does not certify a different integration or release lane.

#### 16. Permission model

Specify state transitions, idempotency, concurrency, cancellation and recovery. Never infer completion from a request being accepted; reconcile the final state with the authoritative source.

#### 17. State machine

Set a measurable budget and name the measurement environment. Avoid unbounded queues, caches and recursion; report variance and compare only equivalent builds and workloads.

#### 18. Lifecycle transitions

List supported platforms, toolchains and versions. Define compatibility, migration and deprecation rules; label experimental paths separately from stable behavior.

#### 19. Concurrency

Define the owner, accepted inputs, produced outputs, supported states and explicit non-goals. Keep the contract beside the implementation and link a test that checks it.

#### 20. Locking strategy

Validate untrusted input before side effects. Apply size, time, path and permission bounds; require explicit authorization for destructive or remote actions; fail closed when authority is missing.

#### 21. Cancellation

Name the observable acceptance signal and keep its test deterministic. Record the command, environment and outcome; a green unit test does not certify a different integration or release lane.

#### 22. Retry policy

Specify state transitions, idempotency, concurrency, cancellation and recovery. Never infer completion from a request being accepted; reconcile the final state with the authoritative source.

#### 23. Deadlines and timeouts

Set a measurable budget and name the measurement environment. Avoid unbounded queues, caches and recursion; report variance and compare only equivalent builds and workloads.

#### 24. Deterministic ordering

List supported platforms, toolchains and versions. Define compatibility, migration and deprecation rules; label experimental paths separately from stable behavior.

#### 25. Seed management

Define the owner, accepted inputs, produced outputs, supported states and explicit non-goals. Keep the contract beside the implementation and link a test that checks it.

#### 26. Clock sources

Validate untrusted input before side effects. Apply size, time, path and permission bounds; require explicit authorization for destructive or remote actions; fail closed when authority is missing.

#### 27. Randomness

Name the observable acceptance signal and keep its test deterministic. Record the command, environment and outcome; a green unit test does not certify a different integration or release lane.

#### 28. Persistence

Specify state transitions, idempotency, concurrency, cancellation and recovery. Never infer completion from a request being accepted; reconcile the final state with the authoritative source.

#### 29. Atomic writes

Set a measurable budget and name the measurement environment. Avoid unbounded queues, caches and recursion; report variance and compare only equivalent builds and workloads.

#### 30. Recovery

List supported platforms, toolchains and versions. Define compatibility, migration and deprecation rules; label experimental paths separately from stable behavior.

#### 31. Rollback

Define the owner, accepted inputs, produced outputs, supported states and explicit non-goals. Keep the contract beside the implementation and link a test that checks it.

#### 32. Error taxonomy

Validate untrusted input before side effects. Apply size, time, path and permission bounds; require explicit authorization for destructive or remote actions; fail closed when authority is missing.

#### 33. Diagnostic codes

Name the observable acceptance signal and keep its test deterministic. Record the command, environment and outcome; a green unit test does not certify a different integration or release lane.

#### 34. Logging policy

Specify state transitions, idempotency, concurrency, cancellation and recovery. Never infer completion from a request being accepted; reconcile the final state with the authoritative source.

#### 35. Privacy boundaries

Set a measurable budget and name the measurement environment. Avoid unbounded queues, caches and recursion; report variance and compare only equivalent builds and workloads.

#### 36. Secret handling

List supported platforms, toolchains and versions. Define compatibility, migration and deprecation rules; label experimental paths separately from stable behavior.

</details>

---

> 千级成流，循序见理。


<div align="center">
<img src="config/assets/kaskad-uct-architecture.svg" alt="Kaskad Unified Cascade Theory architecture" width="100%" />
</div>

<sub>Research architecture diagram, not an application screenshot. Finite computational checks support finite cases; they do not replace a general proof.</sub>


## undefined

This engineering guide defines the operating discipline for this repository. Every capability is described through its owner, contract, state, failure mode and verification path. It distinguishes implementation from proposal, local preview from release evidence, and accepted requests from confirmed outcomes.

### Product boundary

Keep product-domain rules, host responsibilities, native mechanisms, external services and generated artifacts separate. The repository is the authority for its own domain. An integration may delegate execution, but it must not silently redefine ownership or bypass domain validation.

### Canonical information

Use one versioned definition for each public contract. Generated files identify their source and regeneration process. Resolve conflicting documentation by locating the authoritative schema, source module or policy, then update dependent material. Never make a visual preview the source of product truth.

### Input discipline

Treat external data as untrusted. Validate types, ranges, encodings, identifiers, paths, file sizes, record counts and required fields. Make defaults explicit. Reject ambiguous or malformed inputs before state changes, and include enough context in diagnostics to help repair them safely.

### State and transaction model

Separate proposed, accepted, executing, completed and failed states. A request accepted by an API is not proof that the remote operation completed. Give mutable state one owner, define its lifetime, and make retries idempotent where the domain permits.

### Determinism and provenance

Record the source revision, configuration, runtime, platform, relevant options and deterministic seed. Keep external or hardware-dependent observations labelled with their conditions. Preserve provenance for screenshots, generated files, manifests, test fixtures and release artifacts.

### Failure handling

Errors need stable identifiers, precise stage information and a safe recovery path. Preserve partial results and state whether a mutation occurred. Never suppress a failure, silently downgrade a required check or claim success based only on an intermediate response.

### Security and least privilege

Authorize state-changing actions explicitly. Keep inspection separate from mutation, use narrow permissions, validate every target and bound resource usage. Do not execute imported content as part of inspection. Redact secrets and treat hashes as byte identity rather than publisher attestation.

### Performance and resource limits

Use bounded memory, queue sizes, timeouts, retries and output. Measure actual workloads and name the platform. Avoid hidden background execution. Cache only data with explicit freshness rules, and make invalidation visible.

### Testing and observability

Test normal, empty, malformed, boundary, stale, repeated, interrupted and partially completed cases. Keep unit, integration, host and platform checks distinct. Structured diagnostics, audit records and test output should make the result reproducible without exposing secrets.

### Compatibility and release

Version public schemas, formats and ABI. Define migration and fallback behavior. Verify packaged contents, checksums and manifests after build. Claim portability, signing or production readiness only after their dedicated checks pass.

### Documentation, accessibility and visual proof

Document exact setup commands, versions, limitations and evidence links. Interactive surfaces need keyboard access, readable contrast and complete loading, empty, error and success states. A screenshot is a capture of a running product at a known revision; architecture diagrams and concept art are labelled separately.

### Project flow

define the finite base-1000 object → state assumptions and claims → enumerate proof obligations → run exact finite computations → publish evidence with proof status. This path models responsibility and evidence; it does not claim that every optional stage is enabled in every build. Verify exact commands, targets, prerequisites and platform notes before treating a stage as available.

### Operational checklist

Keep the following checks visible for this project:

- **01 · Configuration — finite base-1000 representation.** Validate finite base-1000 representation: its input, owner, output and failure boundary; record the revision and runtime environment, and preserve a reproducible result.
- **02 · Input bounds — cascade composition.** Validate cascade composition: its input, owner, output and failure boundary; record the revision and runtime environment, and preserve a reproducible result.
- **03 · Output contract — assumption registry.** Validate assumption registry: its input, owner, output and failure boundary; record the revision and runtime environment, and preserve a reproducible result.
- **04 · Ownership — claim status.** Validate claim status: its input, owner, output and failure boundary; record the revision and runtime environment, and preserve a reproducible result.
- **05 · State transition — proof obligation.** Validate proof obligation: its input, owner, output and failure boundary; record the revision and runtime environment, and preserve a reproducible result.
- **06 · Idempotency — exact integer arithmetic.** Validate exact integer arithmetic: its input, owner, output and failure boundary; record the revision and runtime environment, and preserve a reproducible result.
- **07 · Retry policy — finite enumeration.** Validate finite enumeration: its input, owner, output and failure boundary; record the revision and runtime environment, and preserve a reproducible result.
- **08 · Resource budget — reference implementation.** Validate reference implementation: its input, owner, output and failure boundary; record the revision and runtime environment, and preserve a reproducible result.
- **09 · Path handling — independent cross-check.** Validate independent cross-check: its input, owner, output and failure boundary; record the revision and runtime environment, and preserve a reproducible result.
- **10 · Encoding — counterexample search.** Validate counterexample search: its input, owner, output and failure boundary; record the revision and runtime environment, and preserve a reproducible result.
- **11 · Versioning — boundary conditions.** Validate boundary conditions: its input, owner, output and failure boundary; record the revision and runtime environment, and preserve a reproducible result.
- **12 · Compatibility — induction structure.** Validate induction structure: its input, owner, output and failure boundary; record the revision and runtime environment, and preserve a reproducible result.
- **13 · Deterministic mode — invariant preservation.** Validate invariant preservation: its input, owner, output and failure boundary; record the revision and runtime environment, and preserve a reproducible result.
- **14 · Environment — normalization rule.** Validate normalization rule: its input, owner, output and failure boundary; record the revision and runtime environment, and preserve a reproducible result.
- **15 · Diagnostics — canonical representation.** Validate canonical representation: its input, owner, output and failure boundary; record the revision and runtime environment, and preserve a reproducible result.
- **16 · Logging — overflow analysis.** Validate overflow analysis: its input, owner, output and failure boundary; record the revision and runtime environment, and preserve a reproducible result.
- **17 · Privacy — domain restrictions.** Validate domain restrictions: its input, owner, output and failure boundary; record the revision and runtime environment, and preserve a reproducible result.
- **18 · Authorization — symbolic transformation.** Validate symbolic transformation: its input, owner, output and failure boundary; record the revision and runtime environment, and preserve a reproducible result.
- **19 · Dependency health — proof dependency.** Validate proof dependency: its input, owner, output and failure boundary; record the revision and runtime environment, and preserve a reproducible result.
- **20 · Test isolation — lemma registry.** Validate lemma registry: its input, owner, output and failure boundary; record the revision and runtime environment, and preserve a reproducible result.
- **21 · Fixture quality — theorem statement.** Validate theorem statement: its input, owner, output and failure boundary; record the revision and runtime environment, and preserve a reproducible result.
- **22 · Failure recovery — conjecture status.** Validate conjecture status: its input, owner, output and failure boundary; record the revision and runtime environment, and preserve a reproducible result.
- **23 · Partial results — open problem.** Validate open problem: its input, owner, output and failure boundary; record the revision and runtime environment, and preserve a reproducible result.
- **24 · Performance baseline — reproducible experiment.** Validate reproducible experiment: its input, owner, output and failure boundary; record the revision and runtime environment, and preserve a reproducible result.
- **25 · Accessibility — seeded computation.** Validate seeded computation: its input, owner, output and failure boundary; record the revision and runtime environment, and preserve a reproducible result.
- **26 · Localization — result checksum.** Validate result checksum: its input, owner, output and failure boundary; record the revision and runtime environment, and preserve a reproducible result.
- **27 · Screenshot provenance — test vector.** Validate test vector: its input, owner, output and failure boundary; record the revision and runtime environment, and preserve a reproducible result.
- **28 · Release manifest — property check.** Validate property check: its input, owner, output and failure boundary; record the revision and runtime environment, and preserve a reproducible result.
- **29 · Change review — metamorphic check.** Validate metamorphic check: its input, owner, output and failure boundary; record the revision and runtime environment, and preserve a reproducible result.
- **30 · Known limitations — round-trip property.** Validate round-trip property: its input, owner, output and failure boundary; record the revision and runtime environment, and preserve a reproducible result.
- **31 · Migration — input domain.** Validate input domain: its input, owner, output and failure boundary; record the revision and runtime environment, and preserve a reproducible result.
- **32 · Extension point — output invariant.** Validate output invariant: its input, owner, output and failure boundary; record the revision and runtime environment, and preserve a reproducible result.
- **33 · Cache validity — complexity note.** Validate complexity note: its input, owner, output and failure boundary; record the revision and runtime environment, and preserve a reproducible result.
- **34 · Concurrency — precision statement.** Validate precision statement: its input, owner, output and failure boundary; record the revision and runtime environment, and preserve a reproducible result.
- **35 · Shutdown — finite bound.** Validate finite bound: its input, owner, output and failure boundary; record the revision and runtime environment, and preserve a reproducible result.
- **36 · Data retention — counterexample record.** Validate counterexample record: its input, owner, output and failure boundary; record the revision and runtime environment, and preserve a reproducible result.
- **37 · Export safety — review trail.** Validate review trail: its input, owner, output and failure boundary; record the revision and runtime environment, and preserve a reproducible result.
- **38 · Artifact integrity — source manuscript.** Validate source manuscript: its input, owner, output and failure boundary; record the revision and runtime environment, and preserve a reproducible result.
- **39 · Documentation drift — notation consistency.** Validate notation consistency: its input, owner, output and failure boundary; record the revision and runtime environment, and preserve a reproducible result.
- **40 · Operator feedback — citation provenance.** Validate citation provenance: its input, owner, output and failure boundary; record the revision and runtime environment, and preserve a reproducible result.
- **41 · Recovery checkpoint — versioned definition.** Validate versioned definition: its input, owner, output and failure boundary; record the revision and runtime environment, and preserve a reproducible result.
- **42 · External adapter — schema compatibility.** Validate schema compatibility: its input, owner, output and failure boundary; record the revision and runtime environment, and preserve a reproducible result.
- **43 · Host assumptions — generated appendix.** Validate generated appendix: its input, owner, output and failure boundary; record the revision and runtime environment, and preserve a reproducible result.
- **44 · Security report — test fixture.** Validate test fixture: its input, owner, output and failure boundary; record the revision and runtime environment, and preserve a reproducible result.
- **45 · Regression evidence — release snapshot.** Validate release snapshot: its input, owner, output and failure boundary; record the revision and runtime environment, and preserve a reproducible result.
- **46 · Source provenance — proof review.** Validate proof review: its input, owner, output and failure boundary; record the revision and runtime environment, and preserve a reproducible result.
- **47 · Build reproducibility — claim retraction.** Validate claim retraction: its input, owner, output and failure boundary; record the revision and runtime environment, and preserve a reproducible result.
- **48 · Package layout — known limitation.** Validate known limitation: its input, owner, output and failure boundary; record the revision and runtime environment, and preserve a reproducible result.
- **49 · Install boundary — reproduction guide.** Validate reproduction guide: its input, owner, output and failure boundary; record the revision and runtime environment, and preserve a reproducible result.

### Maintenance principle

Keep each boundary explicit: identify its owner, validate its input, define its output and preserve evidence before the next stage begins. A successful earlier stage is never proof that a later stage completed.

---

> “层层有据，数数归真。”
>
> Layer by layer, grounded in evidence; number by number, return to truth.
