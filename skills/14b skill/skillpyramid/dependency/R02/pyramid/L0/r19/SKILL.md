---
name: dependency-r02-r19
description: |
  Provisional Skill: **Account Index Dependency**
---

### Provisional Skill: **Account Index Dependency**

**Observations Establish:**  
- To deliver the `account_index` output, the `index_accounts` tool must be applied **after** expanding the account group (`expand_account`).  
- The trajectory shows that `expand_account` produces `account_expanded` and `source_rows` (observed in step 2), but the required `account_index` was never generated.  
- Publication failed because the required output (`account_index`) was missing, despite `expand_account` being completed.  

**Untested Possibility vs. Ruled-Out Cases:**  
- **Untested:** Whether `index_accounts` requires additional prerequisites (e.g., `dictionary_attached` from `load_dictionary`) or if `source_rows` alone suffices.  
- **Ruled Out:** The assumption that `expand_account` alone fulfills the deliverable (it only produces `account_expanded` and `source_rows`, not `account_index`).  

**Applicability & Alternatives:**  
- This rule applies to work orders targeting `account_index`: `expand_account` → `index_accounts` → `publish`.  
- Alternative paths (e.g., reordering steps, using `load_dictionary` first) are not confirmed by this trajectory.  

**Cited Trajectory:** R19 (steps 1–4).
