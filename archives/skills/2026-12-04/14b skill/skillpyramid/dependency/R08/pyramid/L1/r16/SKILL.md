---
name: dependency-r08-r16
description: |
  Prerequisite Validation for Indexing and Mapping (Revised)
---

# Prerequisite Validation for Indexing and Mapping

## Purpose  
Ensure `index_accounts` and `map_lines` are only applied after `dictionary_attached` is guaranteed via `load_dictionary`, delegating dictionary attachment to a reusable prerequisite skill.

## When to Use  
When executing `index_accounts` or `map_lines`, if `dictionary_attached` is not already present in `starting_stock` or `available_outputs`.

## Inputs / Expected Context  
- A worksheet state where `index_accounts` or `map_lines` are planned but `dictionary_attached` is missing.  
- No prior execution of `load_dictionary` (dictionary attachment is handled externally via reuse).  

## Workflow  
1. **Inspect** the worksheet to confirm `dictionary_attached` is missing.  
2. **[reuse skill: dictionary-attachment-prerequisite | when: dictionary_attached missing | provides: dictionary_attached]**  
3. After ensuring `dictionary_attached` is present, proceed with `index_accounts` or `map_lines` as needed.  

## Verification  
Confirm `dictionary_attached` is present in the worksheet before applying `index_accounts` or `map_lines`.  

## Constraints / Guardrails  
- Dictionary attachment must be explicitly validated via the reuse reference before indexing/mapping.  
- Avoid redundant expansions (`expand_account`, etc.) as they are unrelated to dictionary attachment.  
- This skill assumes `dictionary_attached` is now guaranteed by the reused prerequisite.  

## Output  
A worksheet with `dictionary_attached` validated via reuse, ready for `index_accounts` or `map_lines` execution.
