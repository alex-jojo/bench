---
name: dependency-fp12-r05
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
To deliver walls with all scheduled openings cut (`walls_with_openings`), first **extrude walls** to generate `wall_solids`, then **resolve door positions** to identify openings, and finally **cut openings** to produce the final output. This sequence is validated by the trajectory’s successful completion.  

**Observed Rules:**  
- `cut_openings` directly produces `walls_with_openings` when applied after `wall_solids` and `door_positions` are available.  
- The required output is only achievable via this specific workflow, as no alternative tool (e.g., `split_intersections` or `weld_endpoints`) generates `walls_with_openings` in the recorded conditions.  

**Untested Possibility:**  
Could `walls_with_openings` be generated without explicitly resolving door positions (`resolve_door_positions`)? The trajectory does not test this, as the step is necessary for the observed outcome.  

**Evidence-Ruled-Out Case:**  
Using `calibrate_east_sheet` or `calibrate_west_sheet` to adjust walls is irrelevant here, as these tools produce metric data (`east_metric`, `west_metric`) unrelated to the required output.  

**Alternative Explanation:**  
The success depends on the order of tools (`extrude_walls` → `resolve_door_positions` → `cut_openings`) and the availability of intermediate outputs, not on the specific tools themselves. Other workflows might achieve the same result if they align with the same dependencies.
