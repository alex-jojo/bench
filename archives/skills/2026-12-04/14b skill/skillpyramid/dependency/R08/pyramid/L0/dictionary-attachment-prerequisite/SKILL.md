---
name: dictionary-attachment-prerequisite
description: |
  Ensure `dictionary_attached` is present via `load_dictionary` as a prerequisite for mapping, indexing, or other operations requiring the account dictionary.
---

# Dictionary-Attachment-Prerequisite  

## Purpose  
Attach the account dictionary to the worksheet using `load_dictionary` as a critical prerequisite for operations like `map_lines` or `index_accounts`, ensuring `dictionary_attached` is available before proceeding.  

## When to Use  
When the deliverable requires `dictionary_attached` to be present in the worksheet and it is not already available in `starting_stock` or `available_outputs`.  

## Inputs / Expected Context  
- A worksheet state where `dictionary_attached` is absent.  
- No prior expansion of account/period/store groups (expansions are irrelevant to dictionary attachment).  

## Workflow  
1. **Inspect** the worksheet to confirm `dictionary_attached` is missing.  
2. **Execute `load_dictionary`** immediately to produce `dictionary_attached`.  
3. **Avoid using `expand_account`, `expand_period`, or `expand_store`** as they do not contribute to dictionary attachment.  

## Verification  
Confirm `dictionary_attached` is present in the worksheet after executing `load_dictionary`.  

## Constraints / Guardrails  
- `load_dictionary` is the only tool that produces `dictionary_attached` (no alternative paths).  
- Expanding groups (store, account, period) is unnecessary and may delay fulfillment.  
- No evidence supports prerequisites for `load_dictionary` (e.g., `index_accounts` or prior expansions).  

## Output  
The worksheet with `dictionary_attached` attached via `load_dictionary`, ready for subsequent operations requiring the dictionary.  

## Reuse Reference  
```text  
[reuse skill: dictionary-attachment-prerequisite | when: dictionary_attached missing | provides: dictionary_attached]  
```
