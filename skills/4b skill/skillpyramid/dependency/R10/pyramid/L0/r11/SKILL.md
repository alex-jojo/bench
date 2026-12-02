---
name: dependency-r10-r11
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The trajectory establishes that attempting to expand the period (`expand_period`) in the absence of an exposed period group voids the candidate, as the operation results in an irreversible failure. This rules out the possibility of successfully materializing the period key through `expand_period` under the recorded conditions.  

**Supported Rules:**  
1. **`expand_period` requires an exposed period group**: The failure to expand the period (terminal `candidate_void`) confirms that the period group was not exposed, making the operation invalid.  
2. **Single-use processing voids the candidate**: Applying `expand_period` without prerequisites permanently voids the candidate, ending the order.  

**Untested Possibility:**  
The period group might have been exposed but the operation was applied incorrectly (e.g., to an invalid period key), though the tool’s description does not specify such constraints.  

**Alternative Explanations:**  
- The period group was not exposed, rendering `expand_period` inapplicable.  
- The operation was applied without sufficient data (e.g., missing period metadata), though the tool’s parameters do not explicitly require this.  

**Citations:**  
- Trajectory ID: `R11`, step 4 (`expand_period`) resulted in `candidate_void` with `irreversible_failure: true`.  
- Terminal state: `task_success: false`, `work_order_ended: true` due to candidate voiding.
