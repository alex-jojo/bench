---
name: dependency-r11-r16
description: |
  Index accounts as prerequisite for mapping lines using apply-index-accounts-tool
---

# Index Accounts Before Mapping Lines

## Purpose
Ensure `index_accounts` is executed before `map_lines` by delegating to the reusable `apply-index-accounts-tool` skill, which generates the required `account_index` output.

## When to Use
When `map_lines` is required in workflows needing account-to-line mappings, and the worksheet contains `base_worksheet` (supplier batch) and `dictionary_attached` (account dictionary).

## Inputs / Expected Context
- `base_worksheet` (supplier batch data)
- `dictionary_attached` (account dictionary file)
- No prior expansions or mappings

## Workflow
1. [reuse skill: apply-index-accounts-tool | when: generating account index | provides: account_index]
2. Confirm `account_index` appears in available outputs
3. Proceed to apply `map_lines` if required by the deliverable

## Verification
- Check that `account_index` is present in available outputs
- Confirm no errors or voids occurred during processing

## Constraints / Guardrails
- Requires `dictionary_attached` to be present in starting_stock
- Fails if applied without the supplier batch data
- Cannot be reused if already completed in this worksheet

## Output
`account_index` (mapping of source accounts to supplier record keys)
