---
name: dependency-r08-r01
description: |
  Provisional Skill: Period Expansion for Handoff with Dictionary Prerequisite
---

# Period Expansion for Handoff with Dictionary Prerequisite

## Purpose  
Expand the period group using `expand_period` to produce `period_expanded` as the deliverable, ensuring the account dictionary is attached via `load_dictionary` if required for subsequent operations.

## When to Use  
When the deliverable requires `period_expanded` and the worksheet lacks `dictionary_attached` (which may be needed for later operations like `map_lines` or `index_accounts`).

## Inputs / Expected Context  
- A worksheet state where `period_expanded` is missing.  
- `dictionary_attached` may or may not be present, depending on prior steps.  

## Workflow  
1. **Inspect** the worksheet to confirm `period_expanded` is missing.  
2. **[reuse skill: dictionary-attachment-prerequisite | when: dictionary_attached missing | provides: dictionary_attached]**  
   - Ensures `dictionary_attached` is available for potential downstream operations.  
3. **Apply `expand_period`** to produce `period_expanded`.  
4. **Publish** when `period_expanded` is available in the worksheet.  

## Verification  
Confirm `period_expanded` is present in the worksheet after applying `expand_period`.  

## Constraints / Guardrails  
- `expand_period` is the only tool that produces `period_expanded` for this deliverable.  
- `dictionary_attached` is not required for this specific deliverable but is ensured as a precaution for potential downstream operations.  
- Avoid using `expand_account`, `expand_store`, or `map_lines` unless needed for other deliverables.  

## Output  
The worksheet with `period_expanded` produced via `expand_period`, and `dictionary_attached` ensured via `load_dictionary` if missing.
