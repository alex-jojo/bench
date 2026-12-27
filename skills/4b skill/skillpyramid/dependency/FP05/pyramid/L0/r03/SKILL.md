---
name: dependency-fp05-r03
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The required deliverable "complete_model" depends on the calibration of the assembled drawing (`metric_mosaic`), which is produced by the `calibrate_mosaic` tool. The trajectory’s failed publication (task_success: false) confirms that `metric_mosaic` was absent, despite the presence of `assembled_plan` and other intermediate outputs. This establishes that **calibrating the assembled drawing** is a necessary step for acceptance, as the evidence rules out the possibility of completing the model without it.  

**Supported Rules:**  
1. **Publication Requirements:** The `publish` tool is only valid when all artifacts (including `metric_mosaic`) required for the deliverable are in the confirmed inventory.  
2. **Processing Dependencies:** `calibrate_mosaic` must be executed to generate `metric_mosaic`, which is critical for the final deliverable.  

**Unresolved Cases:**  
- The trajectory did not include `calibrate_mosaic`, but this step is untested in this instance. While the evidence rules out the possibility of bypassing it, a single case cannot confirm it as a universal requirement.  
- The absence of `metric_mosaic` may stem from missing calibration steps (e.g., `calibrate_east_sheet` or `calibrate_west_sheet`), though these were already present in the starting stock.  

**Citations:**  
- Trajectory ID: `R03`  
- Observation: `publish` rejected the deliverable due to missing `metric_mosaic` (step 6).  
- Available outputs after step 6: `assembled_plan`, `door_positions`, `east_metric`, `source_sheets`, `split_axes`, `wall_axes`, `wall_footprints`, `wall_network`, `wall_solids`, `walls_with_openings`, `west_metric` (missing `metric_mosaic`).
