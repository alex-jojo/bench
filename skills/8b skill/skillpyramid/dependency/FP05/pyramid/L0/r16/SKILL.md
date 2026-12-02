---
name: dependency-fp05-r16
description: |
  Provisional Skill: Sequential Processing for Complete Model Assembly
---

### Provisional Skill: Sequential Processing for Complete Model Assembly  
**Supported Rules**:  
1. **Wall Construction Hierarchy**:  
   - `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` is required to generate `walls_with_openings`.  
   - This sequence ensures wall solids are created, door positions resolved, and openings cut before finalizing walls.  

2. **Room and Floor Integration**:  
   - `trace_rooms` must precede `build_floor_slabs` to establish room boundaries (`room_boundaries`) for floor slab creation.  
   - `build_floor_slabs` depends on room boundaries to produce valid floor slabs.  

3. **Final Publication Dependency**:  
   - `publish` requires all artifacts (`floor_slabs`, `walls_with_openings`, `room_boundaries`, `assembled_plan`, etc.) to be present in the inventory.  

**Applicability**:  
- Valid for instances where starting_stock includes `assembled_plan`, `wall_network`, `split_axes`, `wall_axes`, `east_metric`, and `west_metric`.  
- Assumes door openings are scheduled and require explicit resolution via `resolve_door_positions`.  

**Unresolved Cases**:  
- **Alternative Path**: If `trace_rooms` is omitted, `room_boundaries` might be inferred from other outputs (e.g., `wall_network`), but this is untested.  
- **Tool Redundancy**: `split_intersections` or `weld_endpoints` could theoretically replace parts of the wall network workflow, but their absence in this trajectory rules out their necessity for the current deliverable.  

**Citations**:  
- Trajectory `R16` confirms the sequence produces a valid `complete_model` with `floor_slabs`, `walls_with_openings`, and `room_boundaries`.  
- Observations show each step’s output is critical for subsequent operations (e.g., `cut_openings` depends on `door_positions`).  

**Note**: This skill is instance-specific and cannot generalize to all scenarios.
