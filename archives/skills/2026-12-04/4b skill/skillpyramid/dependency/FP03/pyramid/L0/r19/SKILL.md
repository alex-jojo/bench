---
name: dependency-fp03-r19
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The trajectory confirms that resolving door positions (`resolve_door_positions`) and cutting openings (`cut_openings`) are required to achieve the "complete_model" target. The publication rejection in step 7 (trajectory ID: R19) indicates that the deliverable lacked door openings, as `door_positions` and `walls_with_openings` were not generated.  

**Supported Rules:**  
- **Door openings must be resolved**: The absence of `door_positions` in the final inventory (available_outputs after step 7: `["assembled_plan", "east_metric", "source_sheets", "split_axes", "wall_axes", "wall_footprints", "wall_network", "west_metric"]`) rules out a complete model without this step.  
- **Walls must include openings**: `walls_with_openings` was not produced, implying that `cut_openings` (which generates this output) was unexecuted.  

**Untested Possibility**:  
Whether `resolve_door_positions` can be bypassed by directly using `wall_footprints` or `wall_network` to infer door locations. The evidence does not confirm or deny this alternative.  

**Evidence-Ruled-Out Cases**:  
- The model cannot be considered complete without `door_positions` or `walls_with_openings`, as the publication was rejected.  
- Reusing `wall_footprints` alone is insufficient, as the target explicitly requires "scheduled door openings."  

**Alternative Explanations**:  
- The rejection might stem from incomplete calibration (e.g., `metric_mosaic` not generated), but the trajectory included `stitch_sheets` and `calibrate_east_sheet`, which align with the required outputs.  
- The missing `cut_openings` could be due to a tool error, but the rules state that unexecuted steps are not voided unless explicitly stated.  

**Applicability**:  
This skill applies to work orders requiring door openings in floor plans, emphasizing the necessity of resolving door positions and cutting openings when `door_positions` or `walls_with_openings` are not already in the starting stock.
