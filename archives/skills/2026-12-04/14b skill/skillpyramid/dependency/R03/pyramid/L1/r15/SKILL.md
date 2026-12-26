---
name: dependency-r03-r15
description: |
  Mapping Requires Source Rows with Account Index Generation
---

# Mapping Requires Source Rows with Account Index Generation

## Purpose
Ensure `map_lines` has required prerequisites, including `source_rows` and `account_index` generated via reusable operations.

## When to Use
When executing `map_lines` to assign reporting lines to postings, ensuring both `source_rows` and `account_index` are available as prerequisites.

## Inputs / Expected Context
- Base worksheet with exposed account groups
- `dictionary_attached` already present (from prior `load_dictionary`)
- `source_rows` explicitly available (via expansion or supply)

## Workflow
1. [reuse skill: index-accounts | when: account index needed for mapping | provides: account_index]
2. Apply the `map_lines` tool to the worksheet after confirming both `source_rows` and `account_index` are present in `available_outputs`.

## Verification
Check that both `source_rows` and `account_index` are explicitly listed in `available_outputs` before applying `map_lines`.

## Constraints / Guardrails
- Requires `dictionary_attached` to be present for `index_accounts` execution.
- Cannot proceed if `source_rows` or `account_index` are missing (would void the candidate).
- Does not handle prerequisite expansions or dictionary attachment.

## Output
Successful mapping of source postings to reporting lines, with `mapped_rows` available for subsequent operations.
