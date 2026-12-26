---
name: dependency-r08-r20
description: |
  Provisional Skill: Mapping Source Rows for Deliverable Compliance
---

# Mapping Source Rows for Deliverable Compliance

## Purpose  
Ensure `mapped_rows` are generated via `map_lines` after attaching the account dictionary and expanding groups, fulfilling deliverables requiring source postings per row.  

## When to Use  
When the deliverable requires individual source postings mapped to reporting lines, and the worksheet lacks `dictionary_attached` or `mapped_rows`.  

## Inputs / Expected Context  
- A worksheet with `source_rows` available but no `dictionary_attached`.  
- No prior expansion of account/store groups (expansions are required for mapping).  

## Workflow  
1. **Inspect** the worksheet to confirm `dictionary_attached` is missing and `source_rows` is available.  
2. **Reuse [dictionary-attachment-prerequisite]** to ensure `dictionary_attached` is present via `load_dictionary`.  
3. **Expand account group** using `expand_account` to prepare for mapping.  
4. **Expand store group** using `expand_store` to prepare for mapping.  
5. **Map lines** with `map_lines` to replace `source_rows` with `mapped_rows`.  
6. **Publish** the worksheet after `mapped_rows` are generated (not after aggregation).  

## Verification  
Confirm `mapped_rows` are present in the worksheet and publication succeeds without unnecessary aggregation.  

## Constraints / Guardrails  
- `aggregate` is irrelevant for deliverables requiring `mapped_rows` (step 5 must precede publication).  
- Expanding groups (`expand_account`, `expand_store`) is mandatory for `map_lines` to function.  
- `dictionary_attached` must be present **before** mapping; reuse [dictionary-attachment-prerequisite] to ensure this.  

## Output  
The worksheet with `mapped_rows` generated via `map_lines`, ready for publication as the deliverable of source postings per row.
