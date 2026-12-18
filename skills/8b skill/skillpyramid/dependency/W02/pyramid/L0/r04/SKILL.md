---
name: dependency-w02-r04
description: |
  Provisional Skill: Direct Shaping from Activated Joint
---

### Provisional Skill: Direct Shaping from Activated Joint  
**Supported Rule:** If the `output:activate_joint` is present in starting_stock, the `shape_joint` tool can be applied directly to produce `output:shape_joint` without requiring intermediate steps like calibration or core-forming.  
**Applicability:** Valid for work orders with the target `output:shape_joint` and starting_stock containing `output:activate_joint`.  
**Observed Evidence:**  
- Step 2 applied `shape_joint` immediately after inspection confirmed `output:activate_joint` was available.  
- The shaped joint output was successfully produced and submitted (step 4), fulfilling the target.  
**Unresolved Cases:**  
- **Untested Possibility:** Could other tools (e.g., `calibrate_bench`, `form_core`) be prerequisites in different configurations?  
- **Evidence Rules Out:** No steps involving calibration, core-forming, or packaging were required in this case.  
**Alternative Explanations:**  
- The task’s simplicity may mask hidden dependencies (e.g., implicit resource constraints).  
- The `shape_joint` tool’s input requirements (if any) were satisfied by the starting_stock, but this is unverified for other scenarios.  
**Note:** This rule is context-specific and does not generalize to all work orders.
