---
name: dependency-r12-r17
description: |
  Produce mapped_rows by prioritizing map_lines after ensuring dictionary_attached is available through load-dictionary.
---

# Provisional Skill: Map Lines for Mapped Rows

## Purpose
Produce `mapped_rows` by prioritizing `map_lines` over aggregation, after ensuring the account dictionary is attached via `load-dictionary`.

## When to Use
When the deliverable requires `mapped_rows` and the worksheet lacks `dictionary_attached`, ensuring dictionary attachment is a prerequisite for mapping.

## Inputs / Expected Context
- Base worksheet with `account_index` from starting_stock.
- No existing `dictionary_attached` output.
- `source_rows` available for mapping.

## Workflow
1. [reuse skill: load-dictionary | when: dictionary not attached | provides: dictionary attachment]
2. Confirm `dictionary_attached` appears in `available_outputs` via `inspect` (optional but recommended).
3. Call `map_lines` to assign reporting lines to source accounts, producing `mapped_rows`.
4. If `mapped_rows` succeeds, proceed to `publish`; otherwise, investigate missing prerequisites.

## Verification
Check that `dictionary_attached` is in `available_outputs` before `map_lines`, and confirm `mapped_rows` is generated as the deliverable.

## Constraints / Guardrails
- Requires `load-dictionary` to be called first; skipping voids the candidate irreversibly.
- Cannot proceed without `source_rows` or `account_index` from starting_stock.
- `aggregate` is explicitly excluded as it produces unrelated `store_totals`.

## Output
`mapped_rows` output, confirming reporting lines are assigned to source accounts for publication.
