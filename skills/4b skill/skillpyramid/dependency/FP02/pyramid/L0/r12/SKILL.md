---
name: dependency-fp02-r12
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The sequence of operations `build_wall_footprints`, `extrude_walls`, `resolve_door_positions`, `cut_openings`, `trace_rooms`, and `build_floor_slabs` produces the required `complete_model` when applied in order, given the starting stock includes `assembled_plan`, `metric_mosaic`, and `split_axes`.  

**Observations Establish:**  
- All steps in the trajectory were successfully executed (`processing_completed` status).  
- The final `publish` action was accepted, confirming the presence of all required outputs (`door_positions`, `walls_with_openings`, `floor_slabs`, `room_boundaries`, etc.) in the inventory.  
- The `assembled_plan` and `metric_mosaic` from the starting stock were reused without requiring calibration of individual sheets (`calibrate_east_sheet`, `calibrate_west_sheet`).  

**Untested Possibility vs. Ruled Out:**  
- **Untested:** Using `calibrate_east_sheet` or `calibrate_west_sheet` to refine the `assembled_plan` (though the trajectory did not use them).  
- **Ruled Out:** Repeating completed operations (e.g., `extrude_walls` or `build_floor_slabs`) would void the candidate, as per the rules.  

**Alternative Explanations:**  
- The `split_axes` and `wall_axes` could have been used earlier to refine wall networks, but the trajectory relied on `weld_endpoints` and `trace_rooms` to achieve the final model.  
- The `door_positions` were resolved via `resolve_door_positions`, but alternative tools like `extract_wall_axes` might also identify openings if axes were explicitly aligned.  

**Applicability:**  
This skill applies to work orders where the `assembled_plan` and `metric_mosaic` are pre-existing, and the goal is to assemble walls, floors, and door openings via sequential processing. Unresolved cases include whether calibration tools are strictly unnecessary or if alternative axis-based methods could achieve the same result.
