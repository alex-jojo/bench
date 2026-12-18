---
name: dependency-r12-r11
description: |
  Ensure dictionary attachment before store expansion prerequisites
---

# Store Expansion Prerequisites with Dictionary Attachment  

## Purpose  
Establish the required sequence of operations to expand the store group, starting with dictionary attachment.  

## When to Use  
When the deliverable requires `store_expanded` and the worksheet contains only the base batch.  

## Inputs / Expected Context  
- Base worksheet with `account_index` and `starting_stock`.  
- No existing `dictionary_attached` output.  

## Workflow  
1. [reuse skill: load-dictionary | when: dictionary needed | provides: dictionary attached]  
2. Confirm `dictionary_attached` via `inspect` (optional).  
3. Build `account_index` to link accounts to supplier records.  
4. Expand `account_expanded` and `period_expanded` groups.  
5. Proceed to `expand_store` only after completing steps 1–4.  

## Verification  
Check that `dictionary_attached` appears in `available_outputs` before proceeding.  

## Constraints / Guardrails  
- Requires `account_index` to be present.  
- Cannot proceed without `dictionary_attached`.  
- Premature `expand_store` voids the candidate irreversibly.  

## Output  
`store_expanded` group, contingent on successful completion of prerequisites.
