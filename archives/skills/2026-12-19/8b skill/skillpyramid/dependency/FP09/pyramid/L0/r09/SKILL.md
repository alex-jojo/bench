---
name: dependency-fp09-r09
description: |
  Provisional Skill: Constructing a Complete Floor-Plan Model
---

### Provisional Skill: Constructing a Complete Floor-Plan Model  
**Supported Rules:**  
1. **Sequential Dependency Chain:**  
   - `trace_rooms` → `room_boundaries` (required for floor slab construction).  
   - `build_floor_slabs` (requires `room_boundaries`).  
   - `build_wall_footprints` → `extrude_walls` → `wall_solids` (required for `cut_openings`).  
   - `cut_openings` (requires `wall_solids` and `door_positions`).  
   - Final assembly via `publish` depends on all components: `floor_slabs`, `walls_with_openings`, and `assembled_plan`.  

2. **Calibration Prerequisites:**  
   - `calibrate_east_sheet` and `calibrate_west_sheet` (not explicitly used in this trajectory) are inferred as prerequisites for `stitch_sheets` (not called here), but their absence does not invalidate the workflow since `assembled_plan` is already in starting_stock.  

**Unresolved Cases:**  
- **Alternative Path:** Could `cut_openings` be performed before `extrude_walls`? The evidence rules this out, as `wall_solids` is a prerequisite for `cut_openings` (observed in step 5).  
- **Untested Possibility:** If `split_intersections` or `weld_endpoints` were required, their absence might delay wall network completion, but the trajectory assumes `wall_network` is already available in starting_stock.  

**Observations:**  
- Trajectory **R09** confirms the workflow succeeds by sequentially generating required outputs without conflicts.  
- The `publish` tool is valid only when all artifacts (`floor_slabs`, `walls_with_openings`, `assembled_plan`) are present, as enforced by the final step.  

**Applicability:** This skill applies to instances where starting_stock includes `assembled_plan`, `door_positions`, and wall/room structural outputs, and where the target deliverable requires integrated floor slabs, walls with openings, and calibrated plans.
