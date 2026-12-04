---
name: dependency-r08-r11
description: |
  Expose Account Groups Before Expansion with Dictionary Prerequisite
---

# Expose Account Groups Before Expansion with Dictionary Prerequisite

## Purpose  
Ensure an *exposed account group* exists on the worksheet before applying `expand_account`, while also guaranteeing the account dictionary is attached via `load_dictionary` as a prerequisite for all dependent operations.

## When to Use  
When the worksheet lacks both an explicitly exposed account group and the `dictionary_attached` output, and `expand_account` is required for subsequent processing.

## Inputs / Expected Context  
- A worksheet state where `dictionary_attached` is absent.  
- No explicitly exposed account group present.  
- `expand_account` is required for downstream operations.  

## Workflow  
1. **Reuse dictionary-attachment-prerequisite** to ensure `dictionary_attached` is present.  
2. **Inspect** the worksheet to confirm an exposed account group is missing.  
3. **Execute `expand_account`** only after the exposed group is explicitly available.  
4. **Avoid using `index_accounts` or `map_lines`** as prerequisites for `expand_account`, as they do not create exposed groups.  

## Verification  
- Confirm `dictionary_attached` is present (via reuse reference).  
- Confirm the worksheet contains an explicitly exposed account group.  

## Constraints / Guardrails  
- `expand_account` requires an explicitly exposed group, which is not guaranteed by `index_accounts` or `load_dictionary`.  
- `load_dictionary` must be executed separately to ensure `dictionary_attached` is available.  
- Do not assume `index_accounts` or `map_lines` create exposed groups.  

## Output  
A worksheet with both `dictionary_attached` and an explicitly exposed account group, enabling successful execution of `expand_account`.  

## Reuse Reference  
```text  
[reuse skill: dictionary-attachment-prerequisite | when: dictionary_attached missing | provides: dictionary_attached]  
```
