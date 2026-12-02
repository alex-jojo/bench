---
name: dependency-r02-r10
description: |
  Provisional Skill: Mapping Lines for Reporting-Line Detail with Reuse
---

# Provisional Skill: Mapping Lines for Reporting-Line Detail with Reuse

## Purpose
Provisional Skill: Mapping Lines for Reporting-Line Detail, now using a reusable index-and-map workflow.

## When to Use
When the deliverable is *mapped_rows* and the worksheet includes *period_expanded* and *dictionary_attached*, but lacks *account_index* and *mapped_rows*.

## Inputs / Expected Context
- *period_expanded* (from starting_stock)
- *dictionary_attached* (account dictionary must be loaded)
- No prior *index_accounts* or *map_lines* operations

## Workflow
1. Apply *expand_store* to expose store groups
2. Apply *expand_account* to reveal *source_rows* (prerequisite for mapping)
3. [reuse skill: index-accounts-map-lines | when: deliverable is mapped_rows | provides: mapped_rows]
4. Apply *publish* once *mapped_rows* is available

## Verification
Confirm *mapped_rows* appears in *available_outputs* after the reuse step completes.

## Constraints / Guardrails
- Requires *period_expanded* and *dictionary_attached* to be present
- Cannot be applied if *mapped_rows* already exists
- Avoids redundant operations by assuming no prior indexing/mapping
- *expand_account* must be applied before reusing *index-accounts-map-lines* to ensure *source_rows* are available

## Output
*mapped_rows* with reporting lines assigned to source postings
