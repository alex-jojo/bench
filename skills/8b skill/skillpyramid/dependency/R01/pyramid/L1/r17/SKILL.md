---
name: dependency-r01-r17
description: |
  Ensure dictionary is loaded before mapping, and expand groups as needed before aggregation.
---

# Dependency R01 R17

## Purpose
Load the dictionary, expand required groups, and generate mapped_rows before aggregation to avoid candidate voiding.

## When to Use
When the deliverable requires `mapped_rows` and `store_totals`, ensuring `expand_*` tools are applied before mapping and aggregation.

## Inputs / Expected Context
- `available_outputs` must include `dictionary_attached` from `load_dictionary`.
- Group expansion (period, store, or account) is required as a prerequisite for mapping.

## Workflow
1. **Load Dictionary**: Use `[reuse skill: expand-group | when: group expansion | provides: expanded group]` to expand the required group (period, store, or account) via `expand_*` tools.
2. **Verify Expansion**: Confirm the expanded group (e.g., `period_expanded`) is in `available_outputs` via `inspect`.
3. **Map Lines**: Apply `map_lines` to generate `mapped_rows`, ensuring it is completed before `aggregate`.
4. **Aggregate**: Use `aggregate` to produce `store_totals` only after `mapped_rows` is available.
5. **Publish**: Submit the worksheet once `store_totals` is successfully generated.

## Verification
Check that `mapped_rows` and `store_totals` are present in `available_outputs` and that no `candidate_void` errors occurred due to missing prerequisites.

## Constraints / Guardrails
- **Group Expansion Order**: Expand groups before mapping to avoid voiding candidates.
- **Single Expand Call**: Only one group can be expanded per `expand-group` call; multiple groups require sequential calls.
- **No Redundancy**: Reapplying `expand_*` on an already expanded group voids the candidate.

## Output
The final worksheet with `store_totals` as the deliverable, ensuring all prerequisites (`dictionary_attached`, `mapped_rows`, and expanded groups) are met.
