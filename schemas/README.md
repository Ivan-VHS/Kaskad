# Machine-readable schemas


## 🧸 Kids’ Corner

**What is this?** These files are templates that describe how data should be shaped, like a form with named boxes.

**How do I use it?** Read the schema before making a data file. Check that every required field has the right type and name.

**Remember:** A file can fit the template and still contain a wrong idea or a false mathematical claim. A schema checks shape, not truth.

**Little dictionary:** schema = a data form; field = one named box; validation = checking that the form is filled in correctly.


Schemas define data shape and contract boundaries; they do not prove mathematical truth or algorithmic correctness.

- k3-claim-registry.v1.schema.json describes claim IDs, kinds, dependencies, epistemic states, theorem scopes, and counterexample witnesses.
- k3-reference-vectors.v1.schema.json describes exact K3 operands, coefficients, evaluations, input modes, and operation cases.
- mathematical-formula-passport.v1.schema.json defines the descriptive contract for formula notation, symbol types, domains, semantics, claim references, boundaries and computational provenance. It validates record shape, not mathematical truth.
- oplague-k3-model.v1.schema.json describes the OPlague domain-model contract.
- scientific-review-gate.v1.schema.json describes the auditable 60-criterion scientific-readiness register, its evidence references, statuses and readiness gates.

- k3-self-created-theories.v1.schema.json describes the eight-category, 64-entry K3-SCT-01 research catalogue; schema validation checks data shape, not mathematical maturity.
- gauss-sea-claim-registry.v1.schema.json describes the independent Gauss Sea discipline's typed axioms, definitions, theorem claims, classical imports, and open research problems; schema validation checks registry shape, not mathematical truth.


## KASKAD-SIT — структурные утверждения

- `kaskad-structural-claim-registry.v1.schema.json` описывает версионированный реестр определений, аксиом, теорем, гипотез и контрпримеров.
- `kaskad-structural-claim-dependency-graph.v1.schema.json` описывает производный ориентированный ациклический граф ссылок.

Реестры KASKAD-SIT отделены от K3 и не изменяют схему канонического K3 claim registry.


## AXIOM — вычислительное рассуждение

- axiom-probabilistic-value.v1.schema.json задаёт форму вероятностной величины, единиц, распределения, моментов, вида неопределённости, происхождения и типизированных интервальных свидетельств. Проверка схемы не подтверждает корректность распределения, измерения или физической модели.
