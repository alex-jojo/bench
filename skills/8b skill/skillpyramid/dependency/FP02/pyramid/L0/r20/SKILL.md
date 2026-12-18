---
name: dependency-fp02-r20
description: |
  Provisional Skill: Constructing a Complete Floor-Plan Model
---

### Provisional Skill: Constructing a Complete Floor-Plan Model  
**Supported Rules:**  
1. **Sequential Processing:** To achieve the target deliverable (`complete_model`), the following steps must be executed in this order:  
   - `build_floor_slabs` (produces `floor_slabs`)  
   - `build_wall_footprints` (produces `wall_footprints`)  
   - `extrude_walls` (produces `wall_solids`)  
   - `resolve_door_positions` (produces `door_positions`)  
   - `cut_openings` (produces `walls_with_openings`)  
   - `publish` (requires all prior outputs for final submission).  

2. **Dependency Chain:** The starting stock must include `assembled_plan`, `metric_mosaic`, `room_boundaries`, `source_sheets`, `split_axes`, `wall_axes`, and `wall_network` to enable subsequent operations. These inputs are critical for calibrating and structuring the model.  

**Unresolved Cases:**  
- **Alternative Pathways:** The trajectory does not test whether steps like `calibrate_east_sheet` or `stitch_sheets` could substitute for `assembled_plan` in this context. The current evidence assumes `assembled_plan` is sufficient.  
- **Reordering Flexibility:** While the trajectory follows a linear sequence, the rules do not explicitly rule out reordering steps like `split_intersections` or `weld_endpoints` if their outputs are already present in the starting stock.  

**Observations from Trajectory R20 (FP02):**  
- All steps completed without irreversible failures, confirming the validity of the sequence.  
- The final `publish` action succeeded, indicating the required outputs (`floor_slabs`, `walls_with_openings`, etc.) were fully realized.  
- No evidence exists to validate or invalidate the necessity of calibrating fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) in this instance.  

This skill applies to cases where the starting stock includes the specified preconditions and the deliverable requires structured walls, floors, and door openings. Alternative workflows may exist but are not tested here.
