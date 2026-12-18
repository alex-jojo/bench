---
name: dependency-r05-r09
description: |
  Expand store group before indexing accounts to enable supplier record linkage
---

# Expand Store Before Indexing Accounts

## Purpose
Expand the store group before indexing accounts to ensure access to required source data for supplier record linkage.

## When to Use
When the worksheet requires `account_index` as a deliverable and lacks `store_expanded` or `source_rows`. This rule is validated by trajectory **R09**, where expanding the store group enabled successful indexing.

## Inputs / Expected Context
- `base_worksheet` from starting_stock
- `account_index` from starting_stock (if required by tool constraints)
- `dictionary_attached` from `load-dictionary` (prerequisite for `index_accounts`)

## Workflow
[reuse skill: load-dictionary | when: dictionary_attached needed | provides: dictionary_attached]
1. Call `expand_store` to produce `store_expanded`
2. Verify `store_expanded` is in `available_outputs` via `inspect`
3. Call `index_accounts` to produce `account_index`
4. Publish `account_index` only after completing `expand_store` and `index_accounts`, as demonstrated in **R09**

## Verification
Confirm `dictionary_attached` appears in `available_outputs` after `load-dictionary` execution. Verify `store_expanded` and `account_index` are present before publication.

## Constraints / Guardrails
- Single-use operation: Cannot reapply `load-dictionary` if already performed
- Mandatory prerequisite: `load-dictionary` must precede `index_accounts` when dictionary linkage is required
- Context-dependent: Store expansion may be optional if `source_rows` are preloaded

## Output
`account_index` - Linked supplier records enabling account-to-reporting-line mapping for publication
