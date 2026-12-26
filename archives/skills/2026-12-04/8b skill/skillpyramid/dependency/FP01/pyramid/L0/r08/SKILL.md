---
name: dependency-fp01-r08
description: |
  Skill: Wall Extrusion and Opening Cuts Are Required for Complete Model
---

### Skill: Wall Extrusion and Opening Cuts Are Required for Complete Model  
**Supported Rules**:  
1. **Extrude Walls First**: To generate `wall_solids` (required for `cut_openings`), the `extrude_walls` tool must be used before `cut_openings`.  
   - **Applicability**: Missing in trajectory R08 (steps 1–7 omitted `extrude_walls`).  
   - **Observation**: Trajectory R08 failed publication without `wall_solids` or `walls_with_openings` (outputs not listed in final inventory).  

2. **Door Position Resolution Depends on Wall Solids**: `resolve_door_positions` (step 5) requires `wall_solids` to map openings.  
   - **Applicability**: Valid only if `wall_solids` exists.  
   - **Observation**: Trajectory R08 used `resolve_door_positions` before `extrude_walls`, violating dependency.  

**Unresolved Cases**:  
- **Alternative Path**: Could `stitch_sheets` or `calibrate_mosaic` substitute for `extrude_walls`?  
  - **Evidence Rules Out**: No tool besides `extrude_walls` produces `wall_solids` (required for `cut_openings`).  
- **Floor Slabs Alone**: `build_floor_slabs` (step 7) is insufficient without walls.  
  - **Evidence Rules Out**: Final inventory lacked `walls_with_openings`, a prerequisite for `complete_model`.  

**Provisional Conclusion**:  
Trajectory R08 failed due to omitted `extrude_walls` and `cut_openings`, not due to floor slab construction. A valid workflow must include:  
1. `stitch_sheets` → 2. `extract_wall_axes` → 3. `split_intersections` → 4. `weld_endpoints` → 5. `extrude_walls` → 6. `cut_openings` → 7. `build_floor_slabs` → 8. `publish`.  

**Citation**: Trajectory R08 (steps 1–7), observation of missing `wall_solids` and `walls_with_openings` in final inventory.
