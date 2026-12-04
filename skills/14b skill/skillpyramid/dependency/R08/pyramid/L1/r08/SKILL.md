---
name: dependency-r08-r08
description: |
  Provisional Skill: Expand Period, Account, and Store Groups to Unlock Source Rows with Dictionary Prerequisite
---

# Expand Groups to Unlock Source Rows with Dictionary Prerequisite

## Purpose  
Ensure `source_rows` are available by expanding `period`, `account`, and `store` groups, with prerequisite dictionary attachment via `load_dictionary` for downstream operations.

## When to Use  
When the deliverable requires `source_rows` and the worksheet lacks `dictionary_attached` (needed for subsequent mapping/indexing steps).

## Inputs / Expected Context  
- A worksheet state where `source_rows` is missing and `dictionary_attached` is not present in `starting_stock` or `available_outputs`.  
- No prior expansion of `period`, `account`, or `store` groups.  

## Workflow  
1. **Inspect** the worksheet to confirm `source_rows` is missing and `dictionary_attached` is absent.  
2. **Reuse dictionary-attachment-prerequisite** to ensure `dictionary_attached` is produced via `load_dictionary`.  
3. **Execute `expand_period`** to unlock period-related data.  
4. **Execute `expand_account`** to unlock account-related data.  
5. **Execute `expand_store`** to unlock store-related data.  
6. **Verify** that `source_rows` appears in `available_outputs` after all expansions.  

## Verification  
Confirm `source_rows` is present in the worksheet after all group expansions and dictionary attachment.  

## Constraints / Guardrails  
- `load_dictionary` must be executed before group expansions if `dictionary_attached` is missing.  
- Expanding groups in any other order may delay `source_rows` availability (untested).  
- Dictionary attachment is unrelated to group expansions but required for downstream operations.  

## Output  
The worksheet with `source_rows` unlocked via group expansions and `dictionary_attached` available for subsequent mapping/indexing steps.  

## Reuse Reference  
```text  
[reuse skill: dictionary-attachment-prerequisite | when: dictionary_attached missing | provides: dictionary_attached]  
```
