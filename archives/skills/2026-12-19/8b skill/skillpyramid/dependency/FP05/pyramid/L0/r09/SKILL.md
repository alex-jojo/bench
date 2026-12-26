---
name: dependency-fp05-r09
description: |
  Provisional Skill: Sequential Processing for Complete Model Assembly
---

### Provisional Skill: Sequential Processing for Complete Model Assembly

**Supported Rules:**  
1. **Dependency Chain:**  
   - `extrude_walls` must precede `cut_openings` (wall_solids → walls_with_openings).  
   - `resolve_door_positions` is required before `cut_openings` (door_positions → walls_with_openings).  
   - `trace_rooms` must occur before `build_floor_slabs` (room_boundaries → floor_slabs).  
   - `stitch_sheets` (assembled_plan) and `split_intersections` (split_axes) are foundational inputs for subsequent steps.  

2. **Inventory Utilization:**  
   - Starting_stock items like `assembled_plan`, `wall_network`, and `split_axes` are reused without reprocessing.  
   - `wall_axes` and `wall_footprints` are prerequisites for `extrude_walls` and `cut_openings`.  

**Applicability:**  
This sequence is valid for workflows where:  
- Wall solids and door positions are critical for openings.  
- Room boundaries must be defined before floor slabs are built.  
- Calibration outputs (`east_metric`, `west_metric`) are already aligned via `assembled_plan`.  

**Unresolved Cases:**  
- **Alternative Order:** Could `trace_rooms` be performed after `build_floor_slabs`? The evidence does not rule this out, but the trajectory shows `trace_rooms` precedes `build_floor_slabs`.  
- **Missing Inputs:** If `wall_solids` were absent, `cut_openings` would fail, but the trajectory assumes all starting_stock outputs are available.  

**Cited Trajectory:**  
- **R09** confirms the sequence works when starting_stock includes `assembled_plan`, `split_axes`, `wall_axes`, and `wall_network`.  
- **Observation:** All required outputs (`walls_with_openings`, `floor_slabs`, `room_boundaries`) are generated in order, leading to successful publication.  

**Untested Possibility:**  
If `split_intersections` were omitted, would `wall_network` still suffice for `extrude_walls`? The evidence does not address this, so it remains unresolved.
