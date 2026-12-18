---
name: dependency-r05-r20
description: |
  Generate source_rows by expanding the store group, requiring dictionary attachment as a prerequisite.
---

# Dependency R05-R20: Store Expansion for Source Rows

## Purpose
Produce `source_rows` by expanding the store group, requiring dictionary attachment as a prerequisite for downstream operations.

## When to Use
When the deliverable requires `source_rows` and the starting stock does not include it. This operation must follow `load-dictionary` to ensure dictionary linkage is available.

## Inputs / Expected Context
- `base_worksheet` from starting_stock
- `dictionary_attached` from prior operation (via reuse reference)

## Workflow
[reuse skill: load-dictionary | when: dictionary needed | provides: dictionary_attached]
1. Call `inspect` to confirm `dictionary_attached` is in `available_outputs`
2. If `source_rows` is missing:
   a. Call `expand_store` to produce `store_expanded`
   b. Verify `source_rows` appears in `available_outputs` via `inspect`
3. Proceed to subsequent operations requiring `source_rows`

## Verification
Confirm `dictionary_attached` and `source_rows` both appear in `available_outputs` after completing steps 1-2. Failure to produce either voids the candidate.

## Constraints / Guardrails
- Mandatory prerequisite: `load_dictionary` must complete successfully before this skill
- Single-use operation: Cannot reapply `expand_store` if already performed
- Tool-specific: `expand_store` produces `store_expanded`, not `source_rows` directly

## Output
`source_rows` - Expanded store group data required for mapping and publication
