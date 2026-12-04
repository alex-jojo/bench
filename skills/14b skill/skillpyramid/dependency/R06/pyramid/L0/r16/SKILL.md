---
name: dependency-r06-r16
description: |
  Provisional Skill: **Account Index Prerequisite for Mapping**
---

### Provisional Skill: **Account Index Prerequisite for Mapping**

**Supported Rule:**  
The `map_lines` operation requires the `account_index` output (produced by `index_accounts`) to be completed before it can be applied. In trajectory **R16**, attempting `map_lines` without first invoking `index_accounts` caused irreversible failure (`candidate_void`). This establishes that `index_accounts` is a prerequisite for `map_lines`.

**Applicability:**  
- **Required Order:** `index_accounts` must precede `map_lines` to avoid voiding the candidate.  
- **Observed Dependencies:** `expand_store` (to generate `source_rows`) and `load_dictionary` (to attach the account dictionary) were correctly executed in R16 but failed to resolve the dependency on `account_index`.

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled Out:** Applying `map_lines` without `account_index` is invalid (evidenced by R16's failure).  
- **Untested:** Whether other prerequisites (e.g., `expand_account`) are also required for `map_lines`—this trajectory does not confirm or refute this.  

**Alternative Explanations Preserved:**  
- The failure in R16 might also involve missing `store_expanded` or `period_expanded` groupings, but these were present in the starting stock.  
- The necessity of `dictionary_attached` for `map_lines` is implied but not definitively proven here.  

**Trajectory Evidence:**  
- **R16 Steps 2–3:** `expand_store` and `load_dictionary` succeeded but did not enable `map_lines` due to missing `account_index`.  
- **R16 Step 4:** `map_lines` triggered `candidate_void`, confirming the dependency on `index_accounts`.  

**Actionable Insight:**  
Always invoke `index_accounts` before `map_lines` to ensure the account index is available for mapping operations.
