---
name: dependency-r12-r05
description: |
  Reporting-Line Assignment Workflow reusing load-dictionary for dictionary attachment
---

# Provisional Skill: Reporting-Line Assignment Workflow  
## Purpose
Assign reporting lines to original postings using a reusable dictionary attachment operation.

## When to Use
When the worksheet requires dictionary attachment to link source accounts to supplier records, typically before mapping or aggregation steps. [reuse skill: load-dictionary | when: dictionary attachment required | provides: dictionary attachment]

## Inputs / Expected Context
- Base worksheet with `account_index` and `starting_stock` containing necessary data.
- No existing `dictionary_attached` output.
- `source_rows` accessible via `expand_period` (or other expansions if not preloaded).

## Workflow
1. [reuse skill: load-dictionary | when: dictionary attachment required | provides: dictionary attachment]
2. Confirm availability via `inspect` (optional but recommended).
3. Expand period group to unlock source rows: `expand_period`.
4. Perform mapping: `map_lines` produces `mapped_rows` directly if `dictionary_attached` and `source_rows` are present.
5. Publish deliverable: `publish` can be executed immediately after `map_lines` if `mapped_rows` meets requirements.

## Verification
Check that `dictionary_attached` appears in `available_outputs` after dictionary attachment. Confirm `mapped_rows` exists for successful reporting-line assignment.

## Constraints / Guardrails
- Requires `account_index` in `starting_stock` or `available_outputs`.
- Cannot reuse if `dictionary_attached` already exists.
- Failure to meet prerequisites voids the candidate irreversibly.
- Store expansion (`expand_store`) is not required if `store_expanded` is in `starting_stock`.

## Output
`mapped_rows` with reporting lines assigned, ready for aggregation or publication.
