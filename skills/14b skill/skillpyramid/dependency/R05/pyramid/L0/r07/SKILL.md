---
name: dependency-r05-r07
description: |
  Provisional Skill for Instance R07
---

### Provisional Skill for Instance R07

**Supported Rule**:  
When the worksheet lacks `dictionary_attached`, `mapped_rows`, and `store_totals`, the sequence **load_dictionary → map_lines → aggregate → publish** completes the deliverable with minimal calls. This path was validated in trajectory R07, where all operations succeeded, and publication was accepted.

**Applicability**:  
- **Required Conditions**:  
  - Starting stock must include `source_rows`, `account_index`, and expanded groups (`account_expanded`, `period_expanded`, `store_expanded`).  
  - No prior use of `index_accounts`, `expand_*`, or `inspect` steps (as these were not needed here).  

- **Unresolved Cases**:  
  - **Untested Possibilities**:  
    - Could `index_accounts` or `expand_*` steps be substituted if starting stock is incomplete?  
    - Might reordering steps (e.g., `inspect` before `load_dictionary`) yield equivalent results?  
    - Could `map_lines` succeed without `dictionary_attached` if the dictionary is implicitly available?  
  - **Evidence-Ruled-Out Cases**:  
    - Applying `aggregate` before `map_lines` would fail, as `mapped_rows` is a prerequisite for aggregation (trajectory R07’s success depends on this dependency).  
    - Reusing `store_totals` from prior steps would void the candidate (trajectory R07’s steps were single-use and irreversible).  

**Preserved Alternatives**:  
- If starting stock lacks expanded groups, `expand_store`, `expand_period`, or `expand_account` might be required.  
- If `account_index` is missing, `index_accounts` could be necessary before `map_lines`.  

**Observations from R07**:  
- `load_dictionary` attaches the dictionary, enabling `map_lines` to assign reporting lines.  
- `aggregate` produces `store_totals`, fulfilling the deliverable’s requirement for "one signed total per period, store, and reporting line."  
- No resource exhaustion occurred (work_units remained at 4 after publication).  

**Limitations**:  
This rule applies only to cases where starting stock includes all prerequisites. Other configurations may require different steps.
