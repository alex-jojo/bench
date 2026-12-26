---
name: dependency-fp04-r10
description: |
  Provisional Skill: Sequential Processing for Complete Model Assembly
---

### Provisional Skill: Sequential Processing for Complete Model Assembly  
**Supported Rules**:  
1. **Dependency Chain**:  
   - `weld_endpoints` → `build_wall_footprints` → `extrude_walls` → `trace_rooms` → `build_floor_slabs` → `resolve_door_positions` → `cut_openings` → `publish`  
   - Each step requires the output of the prior step (e.g., `wall_network` enables `build_wall_footprints`, `wall_solids` enables `cut_openings`).  
2. **Critical Outputs**:  
   - `assembled_plan` and `metric_mosaic` (from starting_stock) are foundational for calibrating and aligning all subsequent operations.  
   - `split_axes` and `wall_axes` (from starting_stock) are prerequisites for `trace_rooms` and `resolve_door_positions`.  

**Observations**:  
- The trajectory confirms that all steps completed without irreversible failure, with `process_score` incrementally increasing (0.125 → 1.0).  
- `publish` succeeded only after all required outputs (`walls_with_openings`, `floor_slabs`, `room_boundaries`, etc.) were in inventory.  

**Untested Possibility**:  
- Could `trace_rooms` or `resolve_door_positions` be reordered? The evidence rules out this alternative, as `room_boundaries` and `door_positions` are explicitly generated in steps 4 and 6, respectively, and are required for final assembly.  

**Unresolved Case**:  
- The role of `calibrate_east_sheet`/`calibrate_west_sheet` (not used in this trajectory) remains untested. The current workflow assumes `metric_mosaic` (from starting_stock) suffices for calibration.  

**Applicability**:  
This skill applies to instances where starting_stock includes `assembled_plan`, `metric_mosaic`, `source_sheets`, `split_axes`, and `wall_axes`. It assumes no missing steps (e.g., `stitch_sheets` is not required here).  

**Citation**: Trajectory `R10` (FP04) demonstrates successful execution of this sequence, with `task_success`: `true`.
