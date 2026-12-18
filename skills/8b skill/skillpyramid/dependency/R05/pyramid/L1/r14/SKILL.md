---
name: dependency-r05-r14
description: |
  Index Accounts Requires Dictionary Attachment and Reuse of load-dictionary
---

# Provisional Skill: Index Accounts Requires Dictionary Attachment

## Purpose
Index accounts by building a batch index that links source accounts to supplier record keys, requiring dictionary attachment as a prerequisite.

## When to Use
When the worksheet requires `dictionary_attached` for account-to-reporting-line linkage before executing `index_accounts`. This operation must precede steps that depend on account dictionary linkage.

## Inputs / Expected Context
- `base_worksheet` from starting_stock
- `account_expanded` from prior expansion operations
- `dictionary_attached` via reuse of `load-dictionary`

## Workflow
1. [reuse skill: load-dictionary | when: dictionary needed | provides: dictionary_attached]
2. Call `index_accounts` to produce `account_index`
3. Verify `account_index` in `available_outputs` via `inspect`

## Verification
Confirm `account_index` appears in `available_outputs` after `index_accounts` execution. Ensure `dictionary_attached` is present via reuse reference verification.

## Constraints / Guardrails
- Mandatory prerequisite: `load-dictionary` must be executed before `index_accounts` to avoid candidate voids
- Single-use operation: Cannot reapply `index_accounts` after failure without restarting the workflow
- Tool-specific: Only produces `account_index`; no other outputs

## Output
`account_index` - Batch index linking source accounts to supplier record keys, enabled by dictionary attachment
