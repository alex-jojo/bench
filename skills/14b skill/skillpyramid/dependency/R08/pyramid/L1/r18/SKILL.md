---
name: dependency-r08-r18
description: |
  Provisional Skill: Expand Store Group for Store Key Materialization with Dictionary Prerequisite
---

# Expand Store Group for Store Key Materialization with Dictionary Prerequisite  

## Purpose  
Ensure `store_expanded` is produced via `expand_store` as a prerequisite for deliverables requiring it, while ensuring `dictionary_attached` is available through a reusable prerequisite.  

## When to Use  
When the deliverable requires `store_expanded` and `dictionary_attached` is not already present in the worksheet.  

## Inputs / Expected Context  
- A worksheet state where `store_expanded` is missing.  
- `dictionary_attached` may be absent (requires `load_dictionary` to be executed first).  

## Workflow  
1. **Inspect** the worksheet to confirm `store_expanded` is missing and check if `dictionary_attached` is present.  
2. **If `dictionary_attached` is missing**, [reuse skill: dictionary-attachment-prerequisite | when: dictionary_attached missing | provides: dictionary_attached].  
3. **Execute `expand_store`** immediately to produce `store_expanded`.  
4. **Avoid using `expand_account`, `expand_period`, or other expansions** as they do not contribute to `store_expanded`.  

## Verification  
Confirm `store_expanded` is present in the worksheet after executing `expand_store`.  

## Constraints / Guardrails  
- `expand_store` is the only tool that produces `store_expanded` (no alternative paths).  
- Expanding groups (account/period) is unnecessary and may delay fulfillment.  
- `dictionary_attached` must be available before executing `expand_store` if required by the worksheet state.  

## Output  
The worksheet with `store_expanded` produced via `expand_store`, and `dictionary_attached` ensured via reuse of `dictionary-attachment-prerequisite` if needed.  

## Reuse Reference  
```text  
[reuse skill: dictionary-attachment-prerequisite | when: dictionary_attached missing | provides: dictionary_attached]  
```
