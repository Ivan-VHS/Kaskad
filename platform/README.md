# Kaskad Scientific Studio

Kaskad is evolving from a mathematical research corpus into an integrated scientific-computing environment. The product direction is Kaskad Studio: one local-first workspace for data, Reaper scripts, numerical experiments, models, visualizations, reproducible workflows and research evidence.

This directory is the product/platform layer. Canonical mathematical research remains under docs/ and is not replaced by application-generated summaries.

## Product contract

The user workflow is continuous: create a project; import and inspect data; explore values and write Reaper scripts; compose calculations and simulations; execute experiments with explicit precision and resource settings; inspect tables, plots and diagnostics; compare runs; export a reproducible report or artifact.

K3 remains a first-class mathematical subsystem inside the environment. It is no longer the definition of the entire product.

## Workspace surfaces

| Surface | Responsibility |
|---|---|
| Project Navigator | Files, datasets, scripts, experiments, models and outputs |
| Reaper Editor | Source editing, diagnostics, refactoring and execution |
| Command Workspace | Interactive calculations, history and structured output |
| Variable Inspector | Values, dimensions, types, units, memory and provenance |
| Data Explorer | Preview, schema, missing values, filters and transformations |
| Plot Studio | Linked 2D/3D plots, heatmaps, contours, vector fields and animation |
| Model & Simulation Lab | Parameters, initial conditions, solver settings and result comparison |
| Workflow Canvas | Typed nodes, dependencies, execution order and reusable pipelines |
| Evidence Inspector | Assumptions, input snapshots, run logs, tolerances and claim links |
| Report Builder | Reproducible reports, notebooks, figures and export bundles |

The target shell is dockable, keyboard-first, high-DPI and accessible. It supports light and dark modes using IVHS Triad 22 semantic tokens. Scientific plots preserve data meaning and are not blindly recolored to match the brand.

## Product modules

The canonical capability inventory is [manifest.v1.json](manifest.v1.json). The intended toolbox covers:

- Core computing: typed scalars, arrays, matrices, tensors, exact and rational values, complex values, units and missing-data semantics.
- Numerical mathematics: linear algebra, interpolation, integration, differentiation, root finding, optimization, statistics and diagnostics.
- Symbolic mathematics: expression trees, assumptions, exact transformations and proof-aware derivations.
- Data science: import, cleaning, joins, grouping, feature preparation and reproducible datasets.
- Visualization: scientific 2D/3D graphics, surfaces, contours, heatmaps, vector fields, networks, dashboards and animation.
- Engineering: signal and image processing, control systems, ODE/PDE solvers, parameter estimation and system identification.
- Simulation: deterministic and stochastic runs, sensitivity analysis and parameter sweeps.
- AI/ML: experiment tracking, model evaluation and provider-gated training/inference.
- Research operations: notebooks, experiment histories, provenance, citations, evidence classification and reproducible reporting.
- Extensibility: versioned toolbox packages and capability-gated CPU/GPU/remote providers.

A module is not considered shipped merely because it appears in this list. Its state is defined in the manifest and by its acceptance tests.

## Architecture and ownership

The authoritative design is [Kaskad Scientific Studio Architecture v1](../docs/KASKAD_SCIENTIFIC_STUDIO_ARCHITECTURE_V1.md).

- Reaper owns canonical mathematical and domain logic.
- Pytyliki is the intended native verification and bounded tooling layer under the existing Kaskad language policy.
- Native platform adapters expose explicit host capabilities; they do not silently redefine mathematical results.
- K3 research records, proof statuses and claim identities remain canonical in the research corpus.
- Data, execution traces and generated artifacts carry versioned schemas and provenance.
- CPU, SIMD, parallel and GPU execution are providers behind a capability contract. A provider is advertised only after conformance and benchmark evidence exists.

The current Reaper implementation still has a compatibility runtime and a partial native AOT subset. The new Reaper source in platform/reaper/scientific_numerics.rpr uses the implemented grammar profile and is marked added, not yet runtime-verified in Kaskad CI. It is not a claim of full native execution or backend parity.

## Current reality vs target

| Capability | State |
|---|---|
| Exact finite K3 arithmetic | Existing reference implementation and tests; language migration remains incomplete |
| Research documents and claim/evidence records | Existing canonical corpus |
| Native search and function-access utilities | Existing C11 targets |
| Research desktop | Existing read-only Win32 workbench; not yet Kaskad Studio |
| Reaper numerical primitives | Starter source added in this branch; runtime and CI verification pending |
| Full arrays/tensors and matrix library | Specified target; not shipped |
| 2D/3D plotting and interactive visualization | Specified target; not shipped |
| Notebook, workflow canvas and data explorer | Specified target; not shipped |
| Optimizers, ODE/PDE solvers, ML and GPU providers | Roadmap; not shipped |

## Versioned workspace contracts

The first portable envelopes now have JSON Schema contracts:

- [Project manifest](../schemas/kaskad_project_v1.schema.json)
- [Dataset manifest](../schemas/kaskad_dataset_v1.schema.json)
- [Workflow graph](../schemas/kaskad_workflow_v1.schema.json)
- [Notebook](../schemas/kaskad_notebook_v1.schema.json)
- [Experiment record](../schemas/kaskad_experiment_v1.schema.json)
- [Plot scene](../schemas/kaskad_plot_v1.schema.json)

These schemas define metadata and interchange boundaries, not a completed runtime, importer, scheduler or renderer. Schema validation and versioned migration fixtures still need to be added to Kaskad CI.

## Local development

The Reaper starter module is platform/reaper/scientific_numerics.rpr. It uses the implemented Reaper syntax profile: craft, make, vary, change, each, loop while, when, yield, indexing and the :: pipeline operator.

Check it with a compatible Reaper checkout/toolchain:

~~~sh
python -m reaper --check platform/reaper/scientific_numerics.rpr
~~~

This command exercises the current compatibility frontend/runtime path. It does not establish native AOT support. Kaskad CI still needs a Reaper conformance invocation before this source can be called verified.

## Engineering rule

Do not market Kaskad as faster or more capable than MATLAB, Julia, Python/NumPy or other scientific platforms until a reproducible workload suite supports the comparison. The target is to exceed them in an integrated workflow and selected measurable workloads, not to replace evidence with slogans.
