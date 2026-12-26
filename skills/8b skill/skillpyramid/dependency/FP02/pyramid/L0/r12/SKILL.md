---
name: dependency-fp02-r12
description: |
  Provisional Skill: Sequential Processing for Complete Floor-Plan Model
---

### Provisional Skill: Sequential Processing for Complete Floor-Plan Model  
**Supported Rules**:  
1. **Wall Construction Hierarchy**:  
   - `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` must occur in sequence to generate `wall_solids`, `door_positions`, and `walls_with_openings`.  
   - **Observation**: Trajectory R12 confirms this chain (steps 1–4) produces required wall components with no irreparable failures.  

2. **Room and Floor Integration**:  
   - `trace_rooms` (step 5) and `build_floor_slabs` (step 6) must follow wall processing to ensure room boundaries and floor slabs align with structural elements.  
   - **Observation**: These steps add `room_boundaries` and `floor_slabs` to the inventory, critical for the final `complete_model`.  

3. **Publication Dependency**:  
   - `publish` requires all artifacts (`assembled_plan`, `walls_with_openings`, `floor_slabs`, `room_boundaries`, etc.) from prior steps.  
   - **Observation**: Trajectory R12’s final step (step 7) succeeds only after all required outputs are available.  

**Unresolved Cases**:  
- **Alternative Orderings**: Could `trace_rooms` or `build_floor_slabs` be performed earlier? The evidence does not test this, but the current sequence avoids conflicts (e.g., floor slabs depend on room boundaries).  
- **Calibration Role**: `calibrate_east_sheet`/`calibrate_west_sheet` are in the initial stock but unused. Their absence does not invalidate the trajectory, but their potential role in `metric_mosaic` remains unexplored.  

**Applicability**: Valid for workflows where wall structures, door openings, and room boundaries are foundational to the final model.  

**Cited Trajectory**: R12 (successful publication with no irreversible failures).
