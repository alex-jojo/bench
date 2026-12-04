---
name: dependency-r11-r19
description: |
  Ensure account index prerequisite for publication
---

# Account Index Prerequisite Verification

## Purpose
Confirm the `account_index` output is available by reusing the shared indexing operation, which is mandatory for downstream processing and publication.

## When to Use
When the worksheet requires `account_index` to proceed with mapping, aggregation, or publication, and the `base_worksheet` and `dictionary_attached` are available.

## Inputs / Expected Context
- `base_worksheet` (supplier batch data)
- `dictionary_attached` (account dictionary file)
- No prior expansions or mappings

## Workflow
1. [reuse skill: apply-index-accounts-tool | when: `base_worksheet` and `dictionary_attached` are available | provides: `account_index`]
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
