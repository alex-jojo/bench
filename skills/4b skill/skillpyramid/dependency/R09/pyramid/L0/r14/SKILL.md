---
name: dependency-r09-r14
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The trajectory demonstrates that applying the `index_accounts` tool without sufficient prerequisites (e.g., fully expanded account or period groups) results in a **candidate void** and terminates the work order. This rules out the possibility of using `index_accounts` as a standalone step without prior expansions.  

**Observations:**  
- **Confirmed Rule:** `index_accounts` requires prerequisite data (e.g., expanded account/period groups) to avoid failure.  
- **Unsupported Possibility:** The failure could stem from missing data (e.g., unlinked accounts) rather than tool misuse, though the evidence does not confirm this.  
- **Untested Case:** Whether `expand_account` or `expand_period` should precede `index_accounts` remains unresolved, as the trajectory only tested `expand_store` first.  

**Applicability:**  
- **Rule:** `index_accounts` must be applied after expanding relevant groups (e.g., `expand_account`, `expand_period`) to avoid voiding the candidate.  
- **Unresolved:** The exact prerequisites for `index_accounts` are not fully validated in this instance.  

**Citation:**  
Trajectory `R14` (steps 2–4) shows `expand_store` succeeded, but `index_accounts` failed, leading to task termination. The terminal outcome (`task_success`: false) confirms the failure of `index_accounts` without further validation.
