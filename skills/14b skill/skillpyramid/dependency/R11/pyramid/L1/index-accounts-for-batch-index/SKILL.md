---
name: index-accounts-for-batch-index
description: |
  Generate account index using supplier batch and attached dictionary
---

# Index Accounts for Batch Index

## Purpose
Produce the `account_index` output by reusing the shared operation of applying the `index_accounts` tool to link source accounts to supplier records.

## When to Use
When the required deliverable is `account_index` and the worksheet contains `base_worksheet` (supplier batch data) and `dictionary_attached` (account dictionary).

## Inputs / Expected Context
- `base_worksheet` (supplier batch data)
- `dictionary_attached` (account dictionary file)
- No prior expansions or mappings

## Workflow
1. [reuse skill: apply-index-accounts-tool | when: generate account index | provides: account_index]
2. Confirm `account_index` appears in available outputs
3. Publish if `account_index` satisfies the deliverable

## Verification
- Check that `account_index` is present in available outputs
- Confirm no errors or voids occurred during processing

## Constraints / Guardrails
- Requires `dictionary_attached` to be present in starting_stock
- Fails if applied without the supplier batch data
- Cannot be reused if already completed in this worksheet

## Output
`account_index` (mapping of source accounts to supplier record keys)
