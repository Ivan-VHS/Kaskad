#!/usr/bin/env bash
set -euo pipefail

repo="${GITHUB_REPOSITORY:-}"
repo="${repo##*/}"
repo="${repo:-$(basename "$PWD")}"
failures=0

require_file() {
  if [[ ! -f "$1" ]]; then
    printf '::error file=%s::required file is missing\n' "$1"
    failures=1
  fi
}

require_dir() {
  if [[ ! -d "$1" ]]; then
    printf '::error file=%s::required directory is missing\n' "$1"
    failures=1
  fi
}

for path in README.md LICENSE CONTRIBUTING.md SECURITY.md; do require_file "$path"; done
for path in .github/workflows docs tests schemas scripts assets; do require_dir "$path"; done
require_file docs/REPOSITORY_STRUCTURE_PROFILE.md
require_file docs/MATHEMATICAL_GLOSSARY.md
require_file docs/SCIENTIFIC_QUALITY_IMPLEMENTATION_PLAN.md
require_file docs/ERRATA.md
require_file scripts/verify-repository-structure.sh

shopt -s nullglob
workflows=(.github/workflows/*.yml .github/workflows/*.yaml)
if (("${#workflows[@]}" == 0)); then
  printf '::error::.github/workflows must contain at least one workflow\n'
  failures=1
fi

case "$repo" in
  Pytyliki)
    for path in src include cmake fixtures; do require_dir "$path"; done
    for path in CMakeLists.txt project-contract.json; do require_file "$path"; done
    ;;
  Reaper)
    for path in reaper language src include stdlib frameworks tests; do require_dir "$path"; done
    for path in CMakeLists.txt project-contract.json; do require_file "$path"; done
    ;;
  OPlague)
    for path in oplague crates tools; do require_dir "$path"; done
    for path in pyproject.toml project-contract.json; do require_file "$path"; done
    ;;
  VentuSample)
    for path in src tests examples; do require_dir "$path"; done
    for path in CMakeLists.txt project-contract.json; do require_file "$path"; done
    ;;
  DAK)
    for path in duckos kernel desktop foundation boot; do require_dir "$path"; done
    for path in CMakeLists.txt package.json engineering-evolution.v1.json; do require_file "$path"; done
    ;;
  Kaskad)
    require_file docs/STRUCTURAL_AND_FACTUAL_ENGINEERING_STANDARD.md
    require_file docs/REPOSITORY_ENGINEERING_AUDIT.md
    require_file docs/DEVELOPMENT_STATUS.md
    require_file docs/REPOSITORY_ARCHITECTURE.md
    for path in src/kaskad_k3 tests/vectors docs/01-foundations docs/02-core-theory docs/03-proofs-and-theorems docs/04-algebra-and-topology docs/05-classical-crosswalk docs/06-open-problems docs/07-applied-models docs/08-computational-evidence formal; do require_dir "$path"; done
    for path in project-contract.json pyproject.toml CITATION.cff CITATION.bib docs/VYUNENKO_THEORY.md docs/REPOSITORY_ARCHITECTURE.md docs/INDEX.md docs/status-and-scope.md docs/roadmap.md formal/README.md; do require_file "$path"; done
    for path in docs/01-foundations/README.md docs/02-core-theory/README.md docs/03-proofs-and-theorems/README.md docs/04-algebra-and-topology/README.md docs/05-classical-crosswalk/README.md docs/06-open-problems/README.md docs/07-applied-models/README.md docs/08-computational-evidence/README.md; do require_file "$path"; done

    # Keep the architecture map tied to the actual legacy/reference modules.
    for path in \
      src/kaskad_k3/__init__.py src/kaskad_k3/core.py src/kaskad_k3/proof_frontier.py \
      src/kaskad_k3/right_zero_words.py src/kaskad_k3/terminal.py \
      tests/framework-mathematics.test.mjs tests/test_core.py tests/test_k3_claim_graph.py \
      tests/test_review_frontier.py tests/test_right_zero_words.py tests/test_terminal.py \
      tests/test_vectors.py tests/vectors/k3-vectors.json; do
      require_file "$path"
    done

    for path in \
      scripts/generate-k3-claim-dependency-graph.mjs \
      scripts/generate-structural-claim-dependency-graph.mjs \
      scripts/sync-vyunenko-docs.mjs scripts/sync_vyunenko_docs.mjs \
      scripts/validate-book-edition.mjs scripts/validate-foundation.mjs \
      scripts/validate-framework-mathematics.mjs scripts/validate-gauss-sea.mjs \
      scripts/validate-integer-multiplicity-evidence.mjs scripts/validate-k3-contract.mjs \
      scripts/validate-kaskad-konyaev-crosswalk.mjs scripts/validate-leibniz-kaskad-crosswalk.mjs \
      scripts/validate-omega-framework.mjs scripts/validate-scientific-review-gate.mjs \
      scripts/validate-structural-claims.mjs scripts/validate_book_edition.mjs \
      scripts/validate_k3_claim_graph.py scripts/verify-repository-structure.sh \
      scripts/verify_repository_structure.sh; do
      require_file "$path"
    done

    for entry in right_zero_words.py terminal.py test_k3_claim_graph.py \
      test_review_frontier.py test_right_zero_words.py test_terminal.py \
      framework-mathematics.test.mjs validate-framework-mathematics.mjs \
      validate-gauss-sea.mjs validate-integer-multiplicity-evidence.mjs \
      validate-kaskad-konyaev-crosswalk.mjs validate-leibniz-kaskad-crosswalk.mjs \
      validate-omega-framework.mjs validate-scientific-review-gate.mjs \
      validate-structural-claims.mjs generate-structural-claim-dependency-graph.mjs; do
      if ! grep -Fq -- "$entry" docs/REPOSITORY_ARCHITECTURE.md; then
        printf '::error file=docs/REPOSITORY_ARCHITECTURE.md::architecture map is missing actual entry: %s\n' "$entry"
        failures=1
      fi
    done
    for link in STRUCTURAL_AND_FACTUAL_ENGINEERING_STANDARD.md REPOSITORY_ENGINEERING_AUDIT.md MATHEMATICAL_GLOSSARY.md SCIENTIFIC_QUALITY_IMPLEMENTATION_PLAN.md ERRATA.md 01-foundations/README.md 02-core-theory/README.md 03-proofs-and-theorems/README.md 04-algebra-and-topology/README.md 05-classical-crosswalk/README.md 06-open-problems/README.md 07-applied-models/README.md 08-computational-evidence/README.md status-and-scope.md roadmap.md REPOSITORY_STRUCTURE_PROFILE.md ../formal/README.md; do
      if ! grep -Fq -- "$link" docs/INDEX.md; then
        printf '::error file=docs/INDEX.md::navigation entry is missing: %s\n' "$link"
        failures=1
      fi
    done
    ;;
  *)
    printf '::error::No repository-specific structure profile for %s\n' "$repo"
    failures=1
    ;;
esac

if ((failures)); then
  printf 'Repository structure validation failed for %s.\n' "$repo"
  exit 1
fi
printf 'Repository structure validation passed for %s.\n' "$repo"
