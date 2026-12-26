---
name: dependency-fp08-r19
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
To generate `walls_with_openings`, first execute `extrude_walls` to produce `wall_solids`, then use `resolve_door_positions` to derive `door_positions`, and finally apply `cut_openings` to create the required output.  

**Observed Rules:**  
1. **Sequence Dependency:** `cut_openings` requires both `wall_solids` (from `extrude_walls`) and `door_positions` (from `resolve_door_positions`) as inputs.  
2. **Single-Use Processing:** Once `walls_with_openings` is generated, it cannot be reprocessed or modified.  

**Untested Possibility:**  
Calibration tools (`calibrate_east_sheet`, `calibrate_west_sheet`, `calibrate_mosaic`) were not used in this trajectory. While calibration might be necessary in other contexts, the evidence here rules out their necessity for this specific task.  

**Alternative Explanation:**  
The success of `cut_openings` in this case relies on the availability of `wall_solids` and `door_positions`, but other combinations (e.g., using `wall_network` instead of `wall_solids`) could theoretically achieve the same result if applicable. However, the trajectory’s confirmed steps do not support such alternatives.  

**Trajectory ID:** R19  
**Key Observations:**  
- `extrude_walls` (Step 1) produced `wall_solids` (available_outputs).  
- `resolve_door_positions` (Step 2) generated `door_positions` (available_outputs).  
- `cut_openings` (Step 3) completed the task by producing `walls_with_openings`.  
- `publish` (Step 4) confirmed acceptance of the final output.
