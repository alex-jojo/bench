---
name: dependency-r12-r19
description: |
  Ensure dictionary is attached before publication using shared load-dictionary skill
---

# Dictionary Attachment and Publication Dependency  
## Purpose  
Ensure the account dictionary is attached to the workbook before attempting publication, using the shared `load-dictionary` skill as a prerequisite.  

## When to Use  
When publication is the final step and the worksheet requires the `dictionary_attached` output to be present.  

## Inputs / Expected Context  
- Base worksheet with `account_index` and `starting_stock` containing necessary data.  
- No existing `dictionary_attached` output.  

## Workflow  
1. [reuse skill: load-dictionary | when: dictionary needed | provides: dictionary attachment]  
2. Verify available outputs via `inspect` to confirm `dictionary_attached` is present.  
3. Proceed to `publish` once prerequisites are met.  

## Verification  
Check that `dictionary_attached` appears in `available_outputs` after the reuse operation completes.  

## Constraints / Guardrails  
- Requires `account_index` to be present in `starting_stock` or available_outputs.  
- Cannot be applied if `dictionary_attached` already exists.  
- Failure to meet prerequisites voids the candidate irreversibly.  

## Output  
`dictionary_attached` output, confirming the dictionary is attached and ready for publication.
