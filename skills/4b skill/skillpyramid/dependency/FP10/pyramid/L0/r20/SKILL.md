---
name: dependency-fp10-r20
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The work order for "Complete floor-plan model" is successfully completed by sequentially applying `build_floor_slabs`, `build_wall_footprints`, `extrude_walls`, `cut_openings`, and `publish`. The required outputs (`floor_slabs`, `wall_solids`, `walls_with_openings`, and `complete_model`) are generated and validated through the trajectory.  

**Observations Establish:**  
- The final `publish` action confirms the deliverable (`complete_model`) is accepted, indicating all required artifacts (`floor_slabs`, `wall_solids`, `walls_with_openings`, `door_positions`, etc.) are in the confirmed inventory.  
- The starting stock (`assembled_plan`, `metric_mosaic`, `room_boundaries`, etc.) and intermediate steps (`wall_network`, `split_axes`) are reused, aligning with the rule that processing is single-use and must avoid redundant operations.  

**Untested Possibility vs. Ruled Out:**  
- **Untested:** Whether calibrating individual fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) was necessary. The trajectory skips these steps, but the starting stock includes `metric_mosaic`, which may imply calibration was already completed.  
- **Ruled Out:** The need for `split_intersections` (to generate `split_axes`) is unnecessary here, as `split_axes` is already in the starting stock. The trajectory’s use of `wall_axes` and `wall_network` suggests axis splitting was preprocessed.  

**Alternative Explanations:**  
- The absence of `split_intersections` could reflect a different workflow where `split_axes` was pre-generated, or the task’s requirements did not demand axis splitting.  
- The success of `publish` hinges on the presence of `door_positions` and `walls_with_openings`, which are explicitly generated in the trajectory, but alternative workflows might rely on different outputs (e.g., `wall_solids` alone).  

**Applicability:**  
This skill applies to instances where the deliverable requires floor slabs, walls, and door openings, and where starting stock includes key intermediate outputs like `assembled_plan` and `metric_mosaic`.
