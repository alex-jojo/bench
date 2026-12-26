---
name: dependency-r08-r17
description: |
  Provisional Skill: Mapping for Reporting Lines
---

# Mapping for Reporting Lines

## Purpose  
Assign a reporting line to each source account (`mapped_rows`) by applying `map_lines`, ensuring `dictionary_attached` is available via prerequisite steps.  

## When to Use  
When the deliverable explicitly requires `mapped_rows` and `source_rows` are already present in the worksheet.  

## Inputs / Expected Context  
- `source_rows` available in starting stock or `available_outputs`  
- `dictionary_attached` may be missing (requires prerequisite handling)  

## Workflow  
1. **Inspect** the worksheet to confirm `source_rows` are present and `dictionary_attached` is missing.  
2. **Reuse [dictionary-attachment-prerequisite]** to ensure `dictionary_attached` is produced via `load_dictionary`.  
3. **Apply `map_lines`** to assign reporting lines to `source_rows`, producing `mapped_rows`.  
4. **Avoid using `aggregate`** (produces unrelated `store_totals` and voids the candidate).  

## Verification  
Confirm `mapped_rows` are present and `store_totals` are absent in the worksheet.  

## Constraints / Guardrails  
- `load_dictionary` must precede `map_lines` (no alternative paths).  
- Expanding groups (`expand_account`, `expand_period`, `expand_store`) is unnecessary and may delay fulfillment.  
- `aggregate` is invalid for deliverables requiring `mapped_rows`.  

## Output  
The worksheet with `mapped_rows` assigned via `map_lines`, confirming successful reporting line mapping.  

## Reuse Reference  
```text  
[reuse skill: dictionary-attachment-prerequisite | when: dictionary_attached missing | provides: dictionary_attached]  
```
