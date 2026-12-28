---
name: dependency-r02-r10
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The trajectory establishes that **mapping lines** (via `map_lines`) is the critical step for assigning reporting lines to source accounts, contingent on prior expansions of `store` and `account` groups, and indexing accounts. The successful publication (`publish`) confirms that `mapped_rows` were generated after these prerequisites.  

**Observed Conditions:**  
- **Confirmed Rule:** `map_lines` requires `account_expanded`, `account_index`, and `period_expanded` (from prior steps) to produce `mapped_rows`.  
- **Tested Possibility:** Expanding `store` first (step 1) and then `account` (step 3) is valid, as it enabled the mapping step (step 4) without conflicts.  
- **Untested Possibility:** Skipping `expand_account` (step 3) might still allow `map_lines` if `source_rows` were directly mapped, but the trajectory’s success rules out this alternative. The evidence shows `account_expanded` is necessary for the mapping to function correctly.  

**Alternative Explanations:**  
- The order of `expand_store` and `expand_account` could theoretically vary, but the trajectory’s sequence was optimal for resource allocation (e.g., `store_expanded` enabled grouping before account-level indexing).  
- The `dictionary_attached` (from starting stock) was not explicitly used in the steps, leaving open the possibility that it could influence mapping logic if required.  

**Applicability:**  
This skill applies to work orders requiring reporting-line assignment, where expanding store/account groups and indexing accounts are prerequisites for `map_lines`. The trajectory’s success validates this workflow under the given conditions.
