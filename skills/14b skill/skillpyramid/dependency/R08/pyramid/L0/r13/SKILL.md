---
name: dependency-r08-r13
description: |
  Provisional Skill: Account Expansion Precedent for Store Expansion
---

### Provisional Skill: Account Expansion Precedent for Store Expansion

**Supported Rule**:  
Expanding the store group (`expand_store`) requires prior expansion of the account group (`expand_account`). Trajectory **R13** demonstrates that attempting `expand_store` without first expanding the account group voids the candidate (observed in step 4). This establishes that **account expansion is a prerequisite** for store expansion in this workflow.

**Applicability**:  
This rule applies when the required output is `store_expanded` and the worksheet lacks `account_expanded`. The failure in R13 confirms that skipping `expand_account` invalidates `expand_store`.

**Unresolved Cases**:  
- Alternative prerequisites (e.g., `map_lines` or `load_dictionary`) are not tested in this trajectory.  
- The necessity of `expand_period` for store expansion remains unproven, as it was executed but not validated as a dependency.  

**Observations from R13**:  
- `expand_store` failed after `expand_period` (steps 2–4), indicating the account group was not expanded.  
- The starting stock included `account_index`, but `account_expanded` was missing, suggesting `expand_account` was unexecuted.  

**Conclusion**:  
To avoid voiding the candidate, prioritize `expand_account` before `expand_store`. This aligns with the dependency structure implied by the failed attempt in R13.
