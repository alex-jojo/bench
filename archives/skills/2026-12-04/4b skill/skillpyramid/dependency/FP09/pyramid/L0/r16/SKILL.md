---
name: dependency-fp09-r16
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The trajectory establishes that the sequence of processing operations (weld_endpoints → resolve_door_positions → trace_rooms → build_floor_slabs → build_wall_footprints → extrude_walls → cut_openings → publish) is necessary to produce the `complete_model` deliverable. The final `publish` action confirms that all required artifacts (`floor_slabs`, `walls_with_openings`, `room_boundaries`, `wall_network`, etc.) are in the inventory, satisfying the work order's target.  

**Observed Rules:**  
1. **Sequential Dependency:** `weld_endpoints` (producing `wall_network`) must precede `resolve_door_positions` (needing `wall_network` for door positioning).  
2. **Required Outputs:** `assembled_plan` (from starting_stock) and `split_axes`, `wall_axes` (from starting_stock) are reused to enable subsequent steps.  
3. **Final Validation:** `publish` is only triggered when all artifacts (e.g., `floor_slabs`, `walls_with_openings`) are confirmed in `available_outputs`.  

**Untested Possibility:**  
Could `calibrate_mosaic` (producing `metric_mosaic`) be used instead of `stitch_sheets` (producing `assembled_plan`) to achieve the final deliverable? The trajectory uses `assembled_plan` from starting_stock, but the evidence does not rule out alternative calibration workflows.  

**Ruled Out:**  
The need to calibrate the mosaic (`calibrate_mosaic`) is unnecessary here, as `assembled_plan` is already available in the starting_stock, eliminating the requirement to register fragments via `stitch_sheets`.  

**Alternative Explanations:**  
- The order of `trace_rooms` and `build_floor_slabs` could theoretically be reversed, but the trajectory’s success implies the current sequence is valid.  
- `cut_openings` depends on `wall_solids` (from `extrude_walls`), which is explicitly produced in the trajectory.
