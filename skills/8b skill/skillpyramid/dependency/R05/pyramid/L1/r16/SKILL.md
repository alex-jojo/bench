---
name: dependency-r05-r16
description: |
  Provisional Skill: Dictionary Attachment as a Prerequisite for Mapping with Reuse
---

# Provisional Skill: Dictionary Attachment as a Prerequisite for Mapping with Reuse

## Purpose
Ensure the account dictionary is attached before mapping operations, using a reusable `load-dictionary` skill to maintain atomicity.

## When to Use
When mapping operations (`map_lines`) require the account dictionary to be attached, but only when it is not already present in `available_outputs`.

## Inputs / Expected Context
- `base_worksheet` from starting_stock
- `expand_store` output from starting_stock (required for `map_lines`)
- `dictionary_attached` may already exist in `available_outputs` if preloaded

## Workflow
1. [reuse skill: load-dictionary | when: dictionary not in available_outputs | provides: dictionary_attached]
2. Inspect `available_outputs` to confirm `dictionary_attached` is present
3. Execute `map_lines` using `source_rows` from `expand_store` and `dictionary_attached`
4. Apply `aggregate` to produce `store_totals` as the final deliverable

## Verification
Confirm `dictionary_attached` appears in `available_outputs` after step 1. If it exists preloaded, skip step 1. Validate `store_totals` is generated through `aggregate` in step 4.

## Constraints / Guardrails
- Single-use: Cannot reapply `load-dictionary` if `dictionary_attached` already exists
- Conditional reuse: Only invoke `load-dictionary` when dictionary is missing
- Mandatory for mapping: Required before `map_lines` when dictionary linkage is needed
- No conflicts: Does not interfere with existing `expand_account`/`expand_period` workflows

## Output
`store_totals` - Aggregated reporting totals derived from mapped source rows
