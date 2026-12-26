---
name: dependency-fp08-r10
description: |
  Provisional Skill:
---

### Provisional Skill:  
**Sequence of Operations for Completing a Floor-Plan Model**  
- **Required Steps**:  
  1. `trace_rooms` → identifies room boundaries (`room_boundaries`).  
  2. `build_floor_slabs` → generates floor slabs (`floor_slabs`).  
  3. `resolve_door_positions` → determines door placements (`door_positions`).  
  4. `cut_openings` → creates walls with openings (`walls_with_openings`).  
  5. `publish` → finalizes the model.  

**Observations Establish**:  
- The trajectory successfully completes the task with the above steps, confirming that the sequence is valid under the recorded conditions (starting_stock includes `assembled_plan`, `wall_solids`, `metric_mosaic`, etc.).  
- The final `publish` action is accepted, validating that all required artifacts (`floor_slabs`, `walls_with_openings`, `room_boundaries`, etc.) are present.  

**Ruled Out**:  
- Calibration tools (`calibrate_east_sheet`, `calibrate_west_sheet`, `calibrate_mosaic`) are not required here, as `metric_mosaic` is already in the starting_stock.  
- Repeated or redundant steps (e.g., `extrude_walls`) are unnecessary, as `wall_solids` is pre-existing.  

**Untested Possibilities**:  
- Alternative ordering of steps (e.g., `extrude_walls` before `cut_openings`) may be valid but is not tested in this instance.  
- Whether `split_intersections` or `weld_endpoints` are required depends on unobserved conditions (e.g., wall network complexity).  

**Alternative Explanations**:  
- The absence of `calibrate_*` tools might be instance-specific (e.g., pre-calibrated fragments in starting_stock).  
- The success of `cut_openings` could rely on prior steps (e.g., `resolve_door_positions`) being completed, but this is not explicitly tested.  

This skill applies to cases where starting_stock includes pre-processed outputs like `assembled_plan`, `wall_solids`, and `metric_mosaic`, eliminating the need for calibration or extrusion.
