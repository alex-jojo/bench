---
name: dependency-r11-r12
description: |
  Dictionary Attachment Prerequisite for Indexing
---

# Dictionary Attachment Prerequisite for Indexing

## Purpose
Ensure the account dictionary is attached before indexing operations by delegating to a reusable indexing workflow.

## When to Use
When the target deliverable requires `account_index` and the worksheet contains `base_worksheet` (supplier batch data) and `dictionary_attached` (account dictionary), but no prior expansions or mappings have been performed.

## Inputs / Expected Context
- `base_worksheet` (supplier batch data)
- `dictionary_attached` (account dictionary file)
- No prior expansions or mappings

## Workflow
1. [reuse skill: apply-index-accounts-tool | when: dictionary attached | provides: account index]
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
