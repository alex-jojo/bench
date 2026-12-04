---
name: dependency-r08-r13
description: |
  Store Expansion Prerequisites with Dictionary Attachment
---

# Store Expansion Prerequisites with Dictionary Attachment

## Purpose  
Ensure `store_expanded` dependencies are satisfied by prioritizing account expansion or mapping operations, with explicit prerequisite validation for dictionary attachment before mapping/indexing steps.

## When to Use  
When attempting `expand_store` after prior period expansion, but with unmet prerequisites like account indexing or mapping that require the account dictionary.

## Inputs / Expected Context  
- A worksheet state where `store_expanded` is unattainable due to missing prerequisites  
- `expand_period` has been attempted but failed to enable store expansion  
- `dictionary_attached` may be missing (requires verification)

## Workflow  
1. **Reuse dictionary attachment**:  
   [reuse skill: dictionary-attachment-prerequisite | when: dictionary_attached missing | provides: dictionary_attached]  
2. **Verify `account_expanded` or `mapped_rows`**:  
   If missing, execute `expand_account` or `map_lines` (which now require `dictionary_attached` as a prerequisite).  
3. **Attempt `expand_store`**:  
   Only after confirming `account_expanded` or `mapped_rows` are present in `available_outputs`.

## Verification  
Confirm `store_expanded` is achievable after satisfying:  
- `dictionary_attached` is present (via reuse reference)  
- `account_expanded` or `mapped_rows` are available in `available_outputs`

## Constraints / Guardrails  
- `expand_store` cannot be applied directly after `expand_period` without prior account expansion/mapping  
- Dictionary attachment (`load_dictionary`) is a mandatory prerequisite for `map_lines` and `index_accounts`  
- Avoid assuming `expand_period` alone enables store expansion

## Output  
A worksheet state where `store_expanded` is attainable after resolving dependencies, with `dictionary_attached` explicitly validated as a prerequisite.
