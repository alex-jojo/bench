---
name: dependency-r12-r10
description: |
  Produce `mapped_rows` for reporting-line detail tasks by expanding store and period, loading dictionary, then mapping and publishing.
---

# Dependency R12-R10: Reporting-Line Detail Mapping

## Purpose
Produce `mapped_rows` for reporting-line detail tasks by expanding store and period groups, attaching the account dictionary, and applying mapping logic.

## When to Use
When the worksheet requires mapping source postings to reporting lines, with dictionary attachment and group expansions as prerequisites.

## Inputs / Expected Context
- Base worksheet with `account_index` and `starting_stock` containing necessary data.
- No existing `dictionary_attached` output.
- No prior `expand_store` or `expand_period` operations.

## Workflow
1. [reuse skill: load-dictionary | when: dictionary not attached | provides: dictionary attachment]
2. Expand the store group using `expand_store`.
3. Expand the period group using `expand_period`.
4. Apply `map_lines` to generate `mapped_rows`.
5. Publish the worksheet to confirm deliverable.

## Verification
Confirm `dictionary_attached` appears in `available_outputs` after step 1. Validate `mapped_rows` is produced and `publish` succeeds.

## Constraints / Guardrails
- Requires `account_index` in `starting_stock` or `available_outputs`.
- Must call `load-dictionary` before group expansions.
- Cannot proceed if `dictionary_attached` already exists.
- Failure to meet prerequisites voids the candidate irreversibly.

## Output
`mapped_rows` output, confirming successful mapping and publication of reporting-line details.
