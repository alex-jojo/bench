---
name: dependency-r12-r12
description: |
  Ensure account_index exists before loading dictionary for mapping operations
---

# Dependency R12: Dictionary Attachment Prerequisites  
## Purpose  
Verify the presence of `account_index` before invoking `load-dictionary` to prevent prerequisite failures.  

## When to Use  
When the worksheet requires dictionary attachment as a prerequisite for mapping or aggregation, but lacks the necessary `account_index`.  

## Inputs / Expected Context  
- Base worksheet with `account_index` or unprocessed `source_rows`.  
- No existing `dictionary_attached` output.  

## Workflow  
[reuse skill: load-dictionary | when: account_index confirmed | provides: dictionary attachment]  
1. Confirm `dictionary_attached` appears in `available_outputs` via `inspect`.  
2. Proceed to `map_lines` or `aggregate` once dictionary is attached.  

## Verification  
Check that `dictionary_attached` is present in `available_outputs` after `load-dictionary` is called.  

## Constraints / Guardrails  
- Requires `account_index` to be present in `starting_stock` or available_outputs.  
- Cannot be applied if `dictionary_attached` already exists.  
- Failure to meet prerequisites voids the candidate irreversibly.  

## Output  
`dictionary_attached` output, confirming dictionary attachment for subsequent mapping/aggregation.
