---
name: dependency-r03-r10
description: |
  Provisional Skill: Mapping Line Assignment Workflow
---

# Mapping Line Assignment Workflow

## Purpose  
Execute a sequence to generate `mapped_rows` by expanding account/period groups, indexing accounts, and mapping lines to postings.

## When to Use  
When the deliverable requires `mapped_rows` and the worksheet contains `store_expanded` and `dictionary_attached` as initial stock.

## Inputs / Expected Context  
- Base worksheet with exposed account groups  
- `store_expanded` and `dictionary_attached` already present  

## Workflow  
1. Apply `expand_account` to unlock account groups  
2. [reuse skill: index-accounts | when: account index needed | provides: account_index]  
3. Apply `expand_period` to resolve time-based groupings  
4. Apply `map_lines` to assign reporting lines to postings  
5. Use `publish` to submit the completed worksheet  

## Verification  
Confirm `mapped_rows` appears in `available_outputs` and `account_index` is explicitly listed as a result of the reuse step.  

## Constraints / Guardrails  
- Requires `dictionary_attached` to be present (from prior `load_dictionary`)  
- If `source_rows` are missing, verify via `inspect` before `expand_period`  
- Avoid applying `aggregate` or `expand_store` unless deliverable requires `store_totals`  

## Output  
`mapped_rows` produced via `map_lines` tool after prerequisite steps
