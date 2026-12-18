---
name: dependency-r09-r17
description: |
  Provisional Skill: Generates `mapped_rows` via `map_lines` after loading the dictionary and expanding required groups using the reusable `expand-group` operation.
---

# Provisional Skill: Mapped Rows Generation

## Purpose
Generate the `mapped_rows` output by applying `map_lines` after loading the dictionary and expanding required groups.

## When to Use
When the deliverable requires `mapped_rows` and the worksheet contains `dictionary_attached` and expanded group outputs (`store_expanded`, `period_expanded`, or `account_expanded`).

## Inputs / Expected Context
- `dictionary_attached` from `load_dictionary`
- Expanded group outputs (`store_expanded`, `period_expanded`, or `account_expanded`) via `expand-group`
- Base supplier batch from the worksheet

## Workflow
1. [reuse skill: expand-group | when: group expansion needed | provides: expanded group output]
2. Apply `load_dictionary` to attach the account dictionary.
3. Use `map_lines` to assign reporting lines to original postings, leveraging expanded groups from step 1.
4. Apply `aggregate` to produce `store_totals` from `mapped_rows`.

## Verification
Confirm `mapped_rows` is available in `available_outputs` after `map_lines` succeeds, and `store_totals` is generated via `aggregate`.

## Constraints / Guardrails
- Group expansion must occur before `map_lines` to ensure prerequisite data availability.
- `aggregate` requires `mapped_rows` as input; failure to produce it voids the candidate.
- Single-use operations: Reapplying `expand-group` or `map_lines` after success invalidates the workflow.

## Output
The `mapped_rows` dataset, ready for aggregation into `store_totals`.
