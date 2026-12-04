---
name: dependency-r08-r14
description: |
  Provisional Skill: Reuse Supplied Outputs and Avoid Redundant Processing with Dictionary Prerequisite
---

### Provisional Skill: Reuse Supplied Outputs and Avoid Redundant Processing with Dictionary Prerequisite

**Supported Rules:**  
- **Reuse existing outputs** (e.g., `account_index` in starting_stock) to avoid voiding the candidate.  
- **Ensure `dictionary_attached` is present** via `load_dictionary` before executing `map_lines` or `index_accounts`.  
- **Avoid applying operations with missing prerequisites** (e.g., `index_accounts` was redundant here, as `account_index` was already supplied).  
- **Prioritize mapping and expansion** to generate required outputs like `source_rows` (e.g., `map_lines` or expanding `store`/`account` groups may be necessary).  

**Applicability:**  
- When `account_index` is already in starting_stock, skip `index_accounts`.  
- If `source_rows` is required but missing, check if `map_lines` or expansions (e.g., `expand_store`, `expand_account`) are needed **after confirming `dictionary_attached` is present**.  

**Unresolved Cases:**  
- Trajectory **R14** failed after voiding the candidate by applying `index_accounts` redundantly. The evidence rules out reindexing when `account_index` is already present.  
- Untested possibilities include whether expanding `store` or `account` groups (instead of `period`) or using `map_lines` could generate `source_rows` directly.  

**Observations from R14:**  
- `inspect` confirmed `account_index` was available initially.  
- `expand_period` added `period_expanded` but did not address the missing `source_rows`.  
- Applying `index_accounts` triggered a void, ending the order prematurely.  

**Alternative Explanations:**  
- The required `source_rows` might be generated via `map_lines` (if `source_rows` is a mapping output) or by expanding nested groups. This trajectory did not test these paths.  

**Workflow Updates:**  
1. **Inspect** the worksheet to confirm `dictionary_attached` is missing.  
2. **Reuse skill: dictionary-attachment-prerequisite** when `dictionary_attached` is missing to ensure it is present before proceeding.  
3. **Reuse existing outputs** (e.g., `account_index` in starting_stock) to avoid voiding the candidate.  
4. **Avoid applying operations with missing prerequisites** (e.g., skip `index_accounts` if `account_index` is already supplied).  
5. **Prioritize mapping and expansion** to generate required outputs like `source_rows` (e.g., `map_lines` or expanding `store`/`account` groups may be necessary).  

**Verification Updates:**  
- Confirm `dictionary_attached` is present in the worksheet after reusing `dictionary-attachment-prerequisite`.  
- Confirm `account_index` is present in starting_stock before skipping `index_accounts`.  

**Constraints / Guardrails Updates:**  
- `load_dictionary` is the only tool that produces `dictionary_attached` (no alternative paths).  
- Expanding groups (store, account, period) is unnecessary and may delay fulfillment.  
- No evidence supports prerequisites for `load_dictionary` (e.g., `index_accounts` or prior expansions).  
- **`dictionary_attached` must be present** before executing `map_lines` or `index_accounts`.  

**Output Updates:**  
- The worksheet with `dictionary_attached` attached via `load_dictionary` and `account_index` reused, ready for subsequent operations requiring the dictionary and mapping/indexing.  

**Reuse Reference:**  
```text
[reuse skill: dictionary-attachment-prerequisite | when: dictionary_attached missing | provides: dictionary_attached]
