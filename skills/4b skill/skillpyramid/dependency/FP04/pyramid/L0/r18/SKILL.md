---
name: dependency-fp04-r18
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The calibration of the east and west fragments (via `calibrate_east_sheet`, `calibrate_west_sheet`) and the assembled mosaic (`calibrate_mosaic`) is required to produce the `complete_model` deliverable.  

**Observations Establish:**  
- The trajectory executed `split_intersections`, `weld_endpoints`, `build_wall_footprints`, `extrude_walls`, and `trace_rooms`, but **failed to include calibration steps** (e.g., `calibrate_east_sheet`, `calibrate_west_sheet`, `calibrate_mosaic`).  
- The final `publish` action was **rejected**, indicating the `complete_model` was not fully generated.  
- The `starting_stock` included `assembled_plan` and `metric_mosaic`, but these may not suffice without calibration.  

**Untested Possibility vs. Ruled-Out Explanation:**  
- **Untested:** Whether `calibrate_mosaic` is strictly required (since `metric_mosaic` is already in `starting_stock`).  
- **Ruled Out:** The steps taken (e.g., `split_intersections`, `weld_endpoints`) are insufficient to generate the `complete_model` without calibration, as the final publication failed.  

**Alternative Explanations:**  
- The `complete_model` might require additional steps (e.g., `stitch_sheets`, `cut_openings`) not included in the trajectory.  
- The rejection could stem from incomplete wall or room data (e.g., missing `door_positions` or `walls_with_openings`).  

**Key Rule:**  
The `publish` tool is only valid when all artifacts (including calibrated outputs) are in the confirmed inventory. Missing calibration steps invalidate the final submission.
