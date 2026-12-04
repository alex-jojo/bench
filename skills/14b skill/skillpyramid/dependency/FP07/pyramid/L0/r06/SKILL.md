---
name: dependency-fp07-r06
description: |
  Provisional Skill: Wall Model Construction Workflow
---

### Provisional Skill: Wall Model Construction Workflow

**Supported Rules**  
- To deliver `walls_with_openings`, the sequence **split_intersections → weld_endpoints → build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings** is required.  
- `split_intersections` must precede `weld_endpoints` to generate `split_axes` (needed for wall_network).  
- `resolve_door_positions` must precede `cut_openings` to provide `door_positions` for scheduled openings.  
- `extrude_walls` depends on `wall_footprints` (produced by `build_wall_footprints`).  

**Applicability**  
- Starting from `wall_axes` (in starting_stock), splitting intersections and welding endpoints creates a valid wall network.  
- `cut_openings` is the final step to produce the target `walls_with_openings`.  

**Unresolved Cases**  
- **Untested possibility**: Whether `trace_rooms` or `build_floor_slabs` are required for `walls_with_openings` (not needed in this trajectory).  
- **Ruled out**: Calibration steps (`calibrate_east_sheet`, `calibrate_west_sheet`, `calibrate_mosaic`) are unnecessary here, as their outputs (`east_metric`, `west_metric`, `metric_mosaic`) were already in starting_stock.  

**Observations**  
- Trajectory **R06** confirms the above sequence with `walls_with_openings` achieved via `cut_openings` (step 7).  
- `inspect` was not needed, as starting_stock and operation order inferred prior steps.  

**Alternative Explanations**  
- `trace_rooms` (step 5) may be part of a parallel workflow for room boundaries but does not affect the wall model delivery.
