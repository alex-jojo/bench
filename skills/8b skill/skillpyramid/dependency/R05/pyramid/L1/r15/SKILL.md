---
name: dependency-r05-r15
description: |
  Provisional Skill: Store Expansion as a Prerequisite for Mapping Lines with Dictionary Load
---

# Store Expansion as a Prerequisite for Mapping Lines

## Purpose
Ensure `store_expanded` is available before mapping lines to produce `store_totals`, with dictionary attachment as a prerequisite.

## When to Use
When the target deliverable requires `store_totals` and the worksheet lacks `store_expanded`. This skill assumes `dictionary_attached` is already available via a prior operation.

## Inputs / Expected Context
- `base_worksheet` from starting_stock
- `dictionary_attached` from a prior `load-dictionary` operation
- `account_index` from starting_stock (if required by tool constraints)

## Workflow
1. [reuse skill: load-dictionary | when: dictionary linkage required | provides: dictionary_attached]
2. Call `expand_store` to produce `store_expanded`
3. Call `map_lines` to assign reporting lines using `store_expanded`
4. Call `aggregate` to produce `store_totals` from mapped rows

## Verification
Confirm `dictionary_attached` appears in `available_outputs` after the reuse reference. Validate `store_expanded` and `store_totals` are present via `inspect` after each dependent operation.

## Constraints / Guardrails
- Mandatory prerequisite: `load-dictionary` must complete successfully before `expand_store`
- Single-use operations: `expand_store`, `map_lines`, and `aggregate` cannot be reapplied
- Tool-specific: `map_lines` requires `store_expanded` in `available_outputs`

## Output
`store_totals` - Aggregated reporting data linked to account dictionary via `dictionary_attached`
