---
name: dependency-fp10-r14
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The trajectory demonstrates that completing the floor-plan model requires sequentially executing **trace_rooms**, **build_floor_slabs**, **build_wall_footprints**, **extrude_walls**, **cut_openings**, and **publish** when all required outputs (e.g., `assembled_plan`, `door_positions`, `metric_mosaic`) are available in the inventory.  

**Observations Establish:**  
- The process score reaches 1.0 (full completion) after all required operations are performed without failure.  
- The final `publish` action is valid because all artifacts (`room_boundaries`, `wall_solids`, `walls_with_openings`) are confirmed in the inventory.  
- The starting stock includes `assembled_plan` and `metric_mosaic`, which may bypass the need for `calibrate_east_sheet`, `calibrate_west_sheet`, or `calibrate_mosaic` in this case.  

**Untested Possibility vs. Ruled Out:**  
- **Untested:** Whether calibrating fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) is required if `assembled_plan` is not pre-existing.  
- **Ruled Out:** The need for `calibrate_mosaic` is invalid here, as `metric_mosaic` is already in the starting stock, and the final publication succeeds without it.  

**Alternative Explanations:**  
- The absence of `split_axes` or `wall_axes` in the final inventory does not invalidate the process, as `assembled_plan` and `wall_network` suffice for publication.  
- The sequence of operations (e.g., `trace_rooms` first) is legally valid but not the only possible order, as independent operations can be reordered.  

**Key Rule:**  
A valid publication occurs **only** when all required artifacts (e.g., `complete_model`) are confirmed in the inventory, regardless of intermediate steps.
