---
name: dependency-r02-r04
description: |
  Account Index Handoff with Shared Workflow
---

# Account Index Handoff Workflow

## Purpose
Generate `account_index` by reusing the shared `index-accounts-map-lines` workflow, then publish if deliverable criteria are met.

## When to Use
When the deliverable is `account_index` and the worksheet lacks `account_index` but has `dictionary_attached` and `source_rows`.

## Inputs / Expected Context
- `dictionary_attached` (account dictionary must be loaded)
- `source_rows` (available via expansion or base worksheet)
- No prior `index_accounts` or `map_lines` operations

## Workflow
1. [reuse skill: index-accounts-map-lines | when: account index needed | provides: mapped rows]
2. Confirm `account_index` is available in `available_outputs` after reuse completes
3. Apply `publish` if deliverable criteria are met

## Verification
Confirm `account_index` appears in `available_outputs` after the reuse step completes.

## Constraints / Guardrails
- Requires `dictionary_attached` and `source_rows` to be present
- Cannot be applied if `account_index` already exists
- Avoids redundant operations by assuming no prior indexing/mapping

## Output
`account_index` generated through the shared `index-accounts-map-lines` workflow
