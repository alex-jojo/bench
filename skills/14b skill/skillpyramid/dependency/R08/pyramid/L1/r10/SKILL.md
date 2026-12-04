---
name: dependency-r08-r10
description: |
  Provisional Skill: **Account and Store Expansion for Mapping**
---

### Provisional Skill: **Account and Store Expansion for Mapping**

**Supported Rule**:  
To produce `mapped_rows` (the required deliverable), expand the account group (`expand_account`) and store group (`expand_store`) first, then load the account dictionary (`load_dictionary`), and finally apply `map_lines`. Publication is valid once `mapped_rows` is available.  

**Applicability**:  
This sequence worked in **trajectory R10** where:  
- `account_expanded` and `store_expanded` were prerequisites for `map_lines` (observed in steps 1–3).  
- `dictionary_attached` was required before mapping (step 2).  
- `source_rows` (from `expand_store`) were necessary for `map_lines` to operate.  

**Unresolved Cases**:  
- **Untested**: Whether `expand_period` or `index_accounts` could be omitted in other scenarios (not needed here as `period_expanded` was in starting_stock and `account_index` was preloaded).  
- **Evidence Rules Out**: The need for `index_accounts` in this case, as `account_index` was already present in starting_stock.  

**Alternative Explanations**:  
- If `account_index` were missing, `index_accounts` might be required before `expand_account`.  
- The order of `expand_account` and `expand_store` might vary if dependencies differ.  

**Trajectory Evidence**:  
- R10: Steps 1–5 confirmed the sequence `expand_account` → [reuse skill: dictionary-attachment-prerequisite | when: dictionary_attached missing | provides: dictionary_attached] → `expand_store` → `map_lines` → `publish` succeeded with 5/5 calls.
