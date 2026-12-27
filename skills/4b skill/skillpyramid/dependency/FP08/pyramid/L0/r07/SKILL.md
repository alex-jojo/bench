---
name: dependency-fp08-r07
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The trajectory confirms that the `resolve_door_positions` tool was not executed, despite the required output `door_positions` being necessary for publication. The evidence rules out the possibility that `door_positions` were already present in the inventory (as no prior tool produces it), while the untested possibility remains that `resolve_door_positions` could have been applied to generate it.  

**Supported Rules:**  
1. **Missing Required Output:** The final `publish` action failed because `door_positions` was not in the confirmed inventory.  
2. **Tool Dependency:** `resolve_door_positions` is the only tool that produces `door_positions`, and it was not called in the trajectory.  
3. **Single-Use Processing:** Repeating or omitting required tools (e.g., `resolve_door_positions`) voids the candidate and ends the order.  

**Unresolved Cases:**  
- The trajectory did not include `resolve_door_positions`, leaving open the possibility that it could have been applied to generate `door_positions` and enable submission.  
- Alternative explanations for the rejection include incomplete wall modeling (e.g., `walls_with_openings` not yet generated) or missing calibration steps (e.g., `metric_mosaic` not fully validated).  

**Citations:**  
- Trajectory ID: `R07`, Step 5 (`publish` failed with `task_success`: false).  
- Starting stock: `assembled_plan`, `metric_mosaic`, `source_sheets`, `wall_axes` (no `door_positions`).  
- Process score: 0.5 (indicating partial completion but missing critical steps).
