---
name: dependency-r08-r12
description: |
  Revised Skill: Dictionary Attachment Prerequisites (with reuse reference)
---

# Dictionary-Attachment Prerequisites (Revised)

## Purpose  
Ensure `dictionary_attached` is present via `load_dictionary` as a prerequisite for mapping, indexing, or other operations requiring the account dictionary, leveraging the standardized atomic workflow.

## When to Use  
When the deliverable requires `dictionary_attached` to be present in the worksheet and it is not already available in `starting_stock` or `available_outputs`.

## Inputs / Expected Context  
- A worksheet state where `dictionary_attached` is absent.  
- No prior expansion of account/period/store groups (expansions are irrelevant to dictionary attachment).  

## Workflow  
1. **Inspect** the worksheet to confirm `dictionary_attached` is missing.  
2. **[reuse skill: dictionary-attachment-prerequisite | when: dictionary_attached missing | provides: dictionary_attached]**  
3. **Proceed** with subsequent operations (e.g., `map_lines`, `index_accounts`) once `dictionary_attached` is confirmed.  

## Verification  
Confirm `dictionary_attached` is present in the worksheet after executing the reuse reference.  

## Constraints / Guardrails  
- `load_dictionary` is the only tool that produces `dictionary_attached` (no alternative paths).  
- Expanding groups (store, account, period) is unnecessary and may delay fulfillment.  
- No prerequisites are required for `load_dictionary` itself (e.g., `index_accounts` or prior expansions).  

## Output  
The worksheet with `dictionary_attached` attached via `load_dictionary`, ready for subsequent operations requiring the dictionary.
