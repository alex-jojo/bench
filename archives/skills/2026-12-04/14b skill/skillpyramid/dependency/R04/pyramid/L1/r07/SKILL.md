---
name: dependency-r04-r07
description: |
  Provisional Skill: Store Total Delivery Workflow with Expansion Reuse
---

# Store Total Delivery Workflow with Expansion Reuse

## Purpose
Materialize store totals by leveraging preloaded expansions and mapping, with optional reuse of group-expansion capabilities if prerequisites are missing.

## When to Use
When the requested deliverable is `store_totals` and the worksheet contains `account_expanded`, `period_expanded`, `store_expanded`, and `source_rows`, or when those expansions are missing and need to be generated explicitly.

## Inputs / Expected Context
- Supplier's batch (`base_worksheet`) is present.
- The deliverable explicitly targets `store_totals`.
- May require `account_expanded`, `period_expanded`, or `store_expanded` as prerequisites (depending on worksheet state).

## Workflow
1. **Check for required expansions**: If `account_expanded`, `period_expanded`, or `store_expanded` are missing from `available_outputs`, [reuse skill: expand-group-for-output-materialization | when: deliverable targets specific group-expanded output | provides: materialized group-expanded output].
2. **Load the account dictionary** (`load_dictionary`) to attach the mapping reference.
3. **Map source rows to reporting lines** (`map_lines`) to generate `mapped_rows`.
4. **Aggregate grouped totals** (`aggregate`) to produce `store_totals`.
5. **Publish** once `store_totals` is available.

## Verification
- Inspection confirms presence of `store_totals` in `available_outputs`.
- If expansions were generated via reuse, they must be validated in `available_outputs` before proceeding.

## Constraints / Guardrails
- Expansions (`account_expanded`, `store_expanded`, etc.) must be generated via `expand_*` tools if missing.
- Dictionary load (`load_dictionary`) must precede `map_lines`.
- Aggregation (`aggregate`) requires `mapped_rows` as input.

## Output
The `store_totals` deliverable, generated through mapping and aggregation of preloaded or newly expanded data.
