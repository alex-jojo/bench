---
name: dependency-r05-r10
description: |
  Generate mapped_rows by expanding period/store groups and applying mapping logic after dictionary attachment.
---

# Dependency R05 R10: Mapped Rows Generation

## Purpose
Produce `mapped_rows` by expanding period/store groups and applying mapping logic after dictionary attachment.

## When to Use
When the worksheet requires `mapped_rows` as the deliverable and `dictionary_attached` is already available from a prior operation.

## Inputs / Expected Context
- `base_worksheet` from starting_stock
- `account_expanded` from starting_stock (satisfies account group requirements)
- `dictionary_attached` from prior operation (e.g., `load-dictionary`)

## Workflow
1. [reuse skill: load-dictionary | when: dictionary needed | provides: dictionary_attached]
2. Call `expand_period` to produce `period_expanded`
3. Call `expand_store` to produce `store_expanded`
4. Call `map_lines` with `period_expanded`, `store_expanded`, and `dictionary_attached` to produce `mapped_rows`

## Verification
Confirm `mapped_rows` appears in `available_outputs` after `map_lines` execution. Failure to produce this output voids the candidate.

## Constraints / Guardrails
- Single-use operation: Cannot reapply `load-dictionary` if already performed
- Mandatory prerequisite: Requires `dictionary_attached` before `map_lines`
- Tool-specific: Only produces `mapped_rows`; no other outputs

## Output
`mapped_rows` - Mapped accounting lines ready for aggregation or publication
