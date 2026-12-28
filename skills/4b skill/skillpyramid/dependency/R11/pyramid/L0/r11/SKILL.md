---
name: dependency-r11-r11
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The expansion of a store group (`expand_store`) requires prior expansion of an account or period group (`expand_account` or `expand_period`) to avoid candidate voiding.  

**Observations Establish:**  
- The `expand_store` tool failed (causing a candidate void) in trajectory `R11` despite being the target output.  
- The required output `store_expanded` was not achieved, and the work order ended prematurely.  
- Prerequisites for `expand_store` (e.g., account or period expansion) were not explicitly fulfilled in the steps taken.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** Whether expanding `expand_account` or `expand_period` first would enable successful `expand_store`.  
- **Ruled-Out:** Directly using `expand_store` without prior account/period expansion is invalid, as it voids the candidate (as seen in `R11`).  

**Alternative Explanations:**  
- The failure could stem from missing data (e.g., unindexed accounts or unmapped lines) rather than tool dependency.  
- The `store_expanded` output might require additional steps (e.g., mapping or aggregation) beyond expansion.  

**Applicability:**  
This rule applies to workflows where store expansion depends on hierarchical group expansions (account/period). Future steps must include `expand_account` or `expand_period` before `expand_store` to avoid voiding.
