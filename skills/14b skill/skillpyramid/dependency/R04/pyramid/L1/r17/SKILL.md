---
name: dependency-r04-r17
description: |
  Provisional Skill: **Map Lines Before Aggregation** with reuse for group expansion
---

# Map Lines Before Aggregation

## Purpose
Ensure `map_lines` is executed before `aggregate` to produce `mapped_rows`, and reuse group-expansion capabilities when applicable.

## When to Use
When the deliverable requires aggregation but no further processing, or when group-expansion operations (e.g., `expand_store`) are needed as standalone deliverables.

## Inputs / Expected Context
- Supplier's batch (`base_worksheet`) is present.
- The deliverable explicitly targets `mapped_rows` for aggregation or a group-expanded output (`store_expanded`, `account_expanded`, `period_expanded`).
- No prerequisites (e.g., `account_index`) are required for the task.

## Workflow
1. If the deliverable targets a group-expanded output (e.g., `store_expanded`):
   [reuse skill: expand-group-for-output-materialization | when: deliverable explicitly requests group-expanded output | provides: materialized group key]
2. If the deliverable requires aggregation:
   - Perform `map_lines` to generate `mapped_rows`.
   - Confirm `mapped_rows` is available before calling `aggregate`.

## Verification
- For group-expansion: Inspection confirms the required group-expanded output is present.
- For aggregation: `mapped_rows` is available in `available_outputs` before calling `aggregate`.

## Constraints / Guardrails
- Do not call `aggregate` before `map_lines` (voids the candidate).
- Use `expand-group-for-output-materialization` only when the deliverable explicitly targets a group-expanded output.
- The worksheet must contain the supplier's batch (`base_worksheet`).

## Output
Either:
- `mapped_rows` for subsequent aggregation, or
- A group-expanded output (`store_expanded`, `account_expanded`, `period_expanded`) via reuse of `expand-group-for-output-materialization`.
