---
name: dependency-r05-r05
description: |
  Ensure dictionary attachment before mapping operations in R05 trajectory
---

# Dependency R05: Mapped Rows with Dictionary Precondition

## Purpose
Enforce prerequisite ordering for mapping operations by delegating dictionary attachment to a reusable skill.

## When to Use
When producing `mapped_rows` in trajectory R05, ensuring `dictionary_attached` is available before `map_lines`.

## Inputs / Expected Context
- `base_worksheet` from starting_stock
- `source_rows` from starting_stock
- `store_expanded` from `expand_store`

## Workflow
1. [reuse skill: load-dictionary | when: dictionary needed | provides: dictionary_attached]
2. Verify `dictionary_attached` is in `available_outputs` via `inspect`
3. Call `expand_store` to produce `store_expanded`
4. Call `map_lines` with `dictionary_attached` and `source_rows` to produce `mapped_rows`

## Verification
Confirm `dictionary_attached` appears in `available_outputs` after reuse, and `mapped_rows` is generated through proper sequencing.

## Constraints / Guardrails
- Must reuse `load-dictionary` before `expand_store` and `map_lines`
- Cannot reorder steps after dictionary attachment
- Single-use operations: Once `dictionary_attached` is produced, it cannot be reapplied

## Output
`mapped_rows` - Mapped posting lines with dictionary linkage enabled through reusable `load-dictionary` skill
