---
name: dependency-r07-r11
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The `expand_account` tool fails when the account group is not exposed, leading to a candidate void. The trajectory shows that after loading the dictionary and indexing accounts, attempting to expand the account group resulted in a void, indicating the operation could not proceed.  

**Observed Conditions:**  
- The `expand_account` step was attempted but caused the candidate to void, ending the work order.  
- The `account_index` and `dictionary_attached` outputs were present, suggesting prerequisites were met, but the account group itself was not exposed.  
- The failure occurred despite sufficient work units (7 initially, 4 remaining after the step).  

**Untested Possibility vs. Ruled-Out Explanation:**  
- **Ruled Out:** The account group was exposed (as the tool’s description states it opens "exposed" groups). The failure likely stems from the group not being exposed, not missing prerequisites.  
- **Untested:** The failure could result from a missing mapping or aggregation step (e.g., `map_lines` or `aggregate`) before expansion, though the trajectory did not attempt these.  

**Alternative Explanations:**  
- The account group might have been nested within another group requiring further expansion (e.g., `expand_store` or `expand_period`).  
- The `expand_account` tool might require additional parameters not specified in the trajectory.  

**Supported Rule:**  
If the account group is not exposed, `expand_account` will void the candidate, as demonstrated by the trajectory’s failure.  

**Trajectory ID:** R11  
**Observation:** Step 4 (`expand_account`) caused a candidate void, ending the work order.
