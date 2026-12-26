---
name: dependency-r11-r14
description: |
  Provisional Skill: Avoid Redundant Dictionary Attachment with Indexing
---

# Provisional Skill: Avoid Redundant Dictionary Attachment with Indexing

## Purpose
Ensure dictionary attachment and account indexing are applied only when necessary to avoid voiding the candidate.

## When to Use
When the starting_stock includes `dictionary_attached` and `account_index` is required for downstream operations like mapping or aggregation.

## Inputs / Expected Context
- `base_worksheet` (supplier batch data)
- `dictionary_attached` (account dictionary file, if present in starting_stock)
- No prior expansions or mappings

## Workflow
1. Confirm `dictionary_attached` is present in starting_stock via inspection  
2. If absent, apply `load_dictionary` to attach the dictionary  
3. [reuse skill: apply-index-accounts-tool | when: account_index required | provides: account_index generation]  
4. Verify both `dictionary_attached` and `account_index` are present in available outputs  
5. Publish if deliverable requirements are satisfied  

## Verification
- Check that `dictionary_attached` is present in available outputs  
- Confirm `account_index` is generated via reuse reference  
- Ensure no errors or voids occurred during processing  

## Constraints / Guardrails
- Requires `dictionary_attached` to be present in starting_stock  
- Fails if applied without the supplier batch data  
- Cannot be reused if already completed in this worksheet  
- `apply-index-accounts-tool` must be called only when `dictionary_attached` is confirmed

## Output
`account_index` (mapping of source accounts to supplier record keys) and validated worksheet state
