---
name: dependency-fp11-r14
description: |
  Skill: Sequential Processing for Complete Model Assembly
---

### Skill: Sequential Processing for Complete Model Assembly  
**Supported Rules**:  
1. **Dependency Order**:  
   - `trace_rooms` → `build_floor_slabs` → `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` → `publish`.  
   - Each step requires the output of the prior step (e.g., `wall_solids` from `extrude_walls` is needed for `cut_openings`).  
2. **Publication Condition**:  
   - `publish` is valid only when `floor_slabs`, `walls_with_openings`, and all required calibration outputs (`east_metric`, `west_metric`, `assembled_plan`) are in inventory.  

**Applicability**:  
This sequence applies to work orders requiring a complete model with floors, walls, and door openings, given starting_stock includes `assembled_plan`, `split_axes`, `wall_network`, and calibrated sheets.  

**Unresolved Cases**:  
- If `resolve_door_positions` or `cut_openings` fail, the workflow must backtrack, but this trajectory shows no such failure.  
- Alternative paths (e.g., skipping `split_intersections`) are invalid here, as `split_axes` is already in starting_stock.  

**Cited Evidence**:  
Trajectory R14 successfully completes the workflow, confirming the dependency chain and publication conditions. The process_score increments with each step, validating the sequence.
