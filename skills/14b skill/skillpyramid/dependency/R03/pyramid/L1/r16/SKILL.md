---
name: dependency-r03-r16
description: |
  Ensure account indexing prerequisite for mapping lines via reuse
---

# Index Accounts Before Mapping Lines

## Purpose  
Delegate account indexing to the shared `index-accounts` skill to satisfy prerequisites for downstream mapping operations.

## When to Use  
When preparing to execute `map_lines` or other operations requiring `account_index` as a dependency.

## Inputs / Expected Context  
- Base worksheet with exposed account groups  
- `dictionary_attached` already present (from prior `load_dictionary`)  

## Workflow  
1. [reuse skill: index-accounts | when: worksheet requires generating account_index as prerequisite | provides: account_index]
2. Confirm `account_index` appears in `available_outputs`.

## Verification  
Check that `account_index` is explicitly listed in `available_outputs` after execution.  

## Constraints / Guardrails  
- Requires `dictionary_attached` to be present in the worksheet.  
- Cannot be used if `dictionary_attached` is missing (would void the candidate).  

## Output  
`account_index` produced via reuse of `index-accounts` tool.
