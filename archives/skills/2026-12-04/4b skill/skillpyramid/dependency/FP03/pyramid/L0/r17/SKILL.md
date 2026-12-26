---
name: dependency-fp03-r17
description: |
  **Skill Output:**
---

**Skill Output:**  
The trajectory for work order `floor-plan-FP03-training-R17` failed to produce `walls_with_openings` because the `cut_openings` tool was never applied. The steps executed included calibrating sheets, stitching fragments, extracting axes, and extruding walls, but none of these generated the required output.  

**Supported Rules:**  
1. **Required Output Rule:** The deliverable `walls_with_openings` is explicitly required and must be produced by the `cut_openings` tool.  
2. **Single-Use Processing:** Repeating or omitting necessary processing (e.g., `cut_openings`) voids the candidate and fails the order.  
3. **Inventory Dependency:** `walls_with_openings` cannot be inferred from intermediate outputs like `wall_solids` or `assembled_plan`.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `walls_with_openings` be generated via an alternative tool (e.g., `split_intersections` or `weld_endpoints`)? The evidence rules this out, as no such tool produces the required output.  
- **Alternative Explanation:** The failure may stem from a missing step in the trajectory, not a rule violation, but the required output was not present in the final inventory.  

**Citation:**  
Trajectory `R17` (instance `FP03`) failed to include `cut_openings` in its steps, leading to a rejected publish. The final inventory lacked `walls_with_openings`, confirming the necessity of this tool.
