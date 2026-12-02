---
name: dependency-r02-r11
description: |
  Expand store with prerequisite mapping via shared workflow
---

# Store Expansion with Prerequisite Mapping

## Purpose
Provision store expansion (`store_expanded`) by leveraging the shared `index-accounts-map-lines` workflow to ensure prerequisite mapping is completed before invoking `expand_store`.

## When to Use
When the deliverable requires `store_expanded` and the worksheet lacks `mapped_rows`, but `dictionary_attached` and `source_rows` are available.

## Inputs / Expected Context
- `dictionary_attached` (account dictionary must be loaded)
- `source_rows` (available via expansion or base worksheet)
- No prior `index_accounts`, `map_lines`, or `expand_store` operations

## Workflow
1. [reuse skill: index-accounts-map-lines | when: mapping required | provides: mapped_rows]
2. Apply `expand_store` to produce `store_expanded` (requires `mapped_rows` from step 1)

## Verification
Confirm both `mapped_rows` (from reuse) and `store_expanded` (from expand_store) appear in `available_outputs`.

## Constraints / Guardrails
- Requires `dictionary_attached` and `source_rows` to be present
- Cannot be applied if `mapped_rows` or `store_expanded` already exist
- `expand_store` may still require `account_expanded` (not covered by this workflow)
- Avoids redundant operations by assuming no prior indexing/mapping

## Output
`store_expanded` with reporting lines assigned through shared mapping workflow
