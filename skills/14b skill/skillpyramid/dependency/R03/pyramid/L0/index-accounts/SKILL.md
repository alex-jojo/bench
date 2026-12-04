---
name: index-accounts
description: |
  Generate account index to link source accounts to supplier keys
---

# Index Accounts  

## Purpose  
Produce the `account_index` output by mapping source accounts to supplier record keys using the `index_accounts` tool.  

## When to Use  
When the worksheet requires an account index as a prerequisite for mapping, aggregation, or expansion operations.  

## Inputs / Expected Context  
- Base worksheet with exposed account groups  
- `dictionary_attached` already present (from prior `load_dictionary`)  

## Workflow  
[reuse skill: index-accounts | when: account index generation needed | provides: account_index output]  

## Verification  
Check that `account_index` is explicitly listed in `available_outputs` after execution.  

## Constraints / Guardrails  
- Requires `dictionary_attached` to be present in the worksheet.  
- Cannot be used if `dictionary_attached` is missing (would void the candidate).  

## Output  
`account_index` produced via `index_accounts` tool.
