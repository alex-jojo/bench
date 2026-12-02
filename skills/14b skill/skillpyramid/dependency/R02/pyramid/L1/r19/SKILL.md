---
name: dependency-r02-r19
description: |
  Account Index Handoff with Shared Mapping Workflow
---

# Account Index Handoff with Shared Mapping Workflow

## Purpose
Generate `mapped_rows` by expanding accounts and delegating index/mapping to shared workflow

## When to Use
When deliverables require `mapped_rows` and the worksheet lacks `source_rows` or `account_index`

## Inputs / Expected Context
- `dictionary_attached` (account dictionary must be loaded)
- No prior `expand_account`, `index_accounts`, or `map_lines` operations

## Workflow
1. Apply `expand_account` to produce `source_rows`
2. [reuse skill: index-accounts-map-lines | when: need to generate mapped_rows | provides: mapped_rows]

## Verification
Confirm `mapped_rows` appears in `available_outputs` after completing the reuse step

## Constraints / Guardrails
- Requires `dictionary_attached` to be present
- Cannot be applied if `source_rows` or `mapped_rows` already exist
- Avoids redundant operations by assuming no prior expansion/indexing

## Output
`mapped_rows` generated through shared mapping workflow
