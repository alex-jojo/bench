---
name: group-expansion-key-materialization
description: |
  Abstract pattern for expanding worksheet groups to produce required key outputs
---

# Group Expansion for Key Materialization

## Purpose
Materialize worksheet keys (account, period, store) by directly expanding the relevant group when the target output is a group-expanded state.

## When to Use
When the deliverable explicitly requires an expanded group output (`account_expanded`, `period_expanded`, or `store_expanded`) and no prior mapping, aggregation, or dictionary attachment is required.

## Inputs / Expected Context
- Required output is one of: `account_expanded`, `period_expanded`, or `store_expanded`
- Starting stock contains the relevant group (account, period, or store) as an exposed group
- No prerequisites like `source_rows`, `account_index`, or `dictionary_attached` are required for this specific deliverable

## Workflow
1. Identify the required output key (e.g., `account_expanded`)
2. Apply the corresponding expand tool (`expand_account`, `expand_period`, or `expand_store`)
3. Confirm the required output appears in `available_outputs`
4. Publish when the worksheet meets the deliverable

## Verification
Check that the required output (e.g., `account_expanded`) is present in `available_outputs` after expansion.

## Constraints / Guardrails
- Only applicable when the deliverable explicitly requires a group-expanded state
- Does not apply to deliverables requiring `mapped_rows`, `store_totals`, or `dictionary_attached`
- Assumes the relevant group is already exposed in the worksheet
- Does not account for dependencies that may require prior expansions (e.g., store expansion needing period expansion first)

## Output
The required group-expanded output (`account_expanded`, `period_expanded`, or `store_expanded`) materialized on the worksheet
