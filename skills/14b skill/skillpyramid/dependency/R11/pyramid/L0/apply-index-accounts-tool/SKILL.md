---
name: apply-index-accounts-tool
description: |
  Apply index_accounts tool to generate account_index mapping
---

# Apply Index Accounts Tool

## Purpose
Execute the `index_accounts` tool operation to create the `account_index` output mapping source accounts to supplier record keys.

## When to Use
When the worksheet contains `base_worksheet` (supplier batch data) and `dictionary_attached` (account dictionary), and `account_index` is needed as a prerequisite for mapping, aggregation, or expansion operations.

## Inputs / Expected Context
- `base_worksheet` (supplier batch data)
- `dictionary_attached` (account dictionary file)
- No prior expansions or mappings

## Workflow
1. Apply `index_accounts` tool directly to the worksheet
2. Confirm `account_index` appears in available outputs

## Verification
- Check that `account_index` is present in available outputs
- Confirm no errors or voids occurred during processing

## Constraints / Guardrails
- Requires `dictionary_attached` to be present in starting_stock
- Fails if applied without the supplier batch data
- Cannot be reused if already completed in this worksheet

## Output
`account_index` (mapping of source accounts to supplier record keys)
