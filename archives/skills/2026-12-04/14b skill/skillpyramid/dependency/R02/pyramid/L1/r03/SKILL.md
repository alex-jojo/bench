---
name: dependency-r02-r03
description: |
  Provisional Skill for Task `ledger-r02-training-03` with reusable mapping workflow
---

# Provisional Skill for Task `ledger-r02-training-03`

## Purpose
Generate `account_expanded` by expanding account groups while optionally delegating to shared mapping workflows when needed.

## When to Use
When the deliverable explicitly requires `account_expanded` or when subsequent processing needs `mapped_rows` after account expansion.

## Inputs / Expected Context
- `dictionary_attached` (account dictionary must be loaded)
- `source_rows` (available via expansion or base worksheet)
- No prior `expand_account`, `index_accounts`, or `map_lines` operations

## Workflow
1. Execute `expand_account` to produce `account_expanded` (required deliverable)
2. [reuse skill: index-accounts-map-lines | when: deliverable requires `mapped_rows` | provides: `mapped_rows` with reporting lines]

## Verification
Confirm `account_expanded` appears in `available_outputs` after step 1. If `mapped_rows` is needed, verify it appears after step 2.

## Constraints / Guardrails
- Requires `dictionary_attached` and `source_rows` to be present
- Cannot be applied if `account_expanded` already exists
- Avoids redundant operations by assuming no prior expansion
- Shared mapping workflow only activates when deliverable explicitly requires `mapped_rows`

## Output
`account_expanded` (primary) with optional `mapped_rows` if deliverable requires it
