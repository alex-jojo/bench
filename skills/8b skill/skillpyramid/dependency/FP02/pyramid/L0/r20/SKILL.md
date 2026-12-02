---
name: dependency-fp02-r20
description: |
  Skill: Sequential Processing for Complete Model Assembly
---

### Skill: Sequential Processing for Complete Model Assembly  
**Supported Rules**:  
1. **Floor and Wall Construction Precedence**: `build_floor_slabs` and `build_wall_footprints` must be executed before `extrude_walls` to generate `wall_solids` (observed in trajectory R20, step 3).  
2. **Door Integration Requirement**: `resolve_door_positions` and `cut_openings` are mandatory steps to produce `walls_with_openings` (trajectory R20, steps 4–5).  
3. **Final Publication Dependency**: `publish` requires all artifacts (`floor_slabs`, `wall_solids`, `walls_with_openings`, etc.) to be present in the inventory (trajectory R20, step 6).  

**Applicability**:  
- Valid for cases where starting_stock includes `assembled_plan`, `metric_mosaic`, `room_boundaries`, `split_axes`, `wall_axes`, and `wall_network` (as in R20).  
- Assumes door openings are defined via `resolve_door_positions` and require `cut_openings` to modify `wall_solids`.  

**Unresolved Cases**:  
- **Alternative Order**: Could `extrude_walls` be skipped if `wall_solids` are already present? The evidence (R20) shows `extrude_walls` is required, but this may depend on initial data availability.  
- **Doorless Models**: If no door openings exist, `resolve_door_positions` and `cut_openings` might be optional, but the trajectory assumes their necessity.  

**Cited Observations**:  
- Trajectory R20’s successful completion relies on the sequence: floor slabs → wall footprints → extruded walls → door resolution → openings → publication.  
- No irreversible failures or voided candidates suggest the steps are valid for this instance.  

**Note**: This skill applies to the specific conditions of R20 and may not generalize to all scenarios without further testing.
