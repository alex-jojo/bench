---
name: dependency-fp11-r09
description: |
  Provisional Skill: Assemble Complete Floor-Plan Model
---

### Provisional Skill: Assemble Complete Floor-Plan Model

**Supported Rules**  
1. **Required Output Components**:  
   - `floor_slabs` (via `build_floor_slabs`)  
   - `walls_with_openings` (requires `extrude_walls` → `wall_solids`, then `cut_openings`)  
   - `door_positions` (via `resolve_door_positions`)  

2. **Dependency Chain**:  
   - `split_intersections` → `weld_endpoints` → `trace_rooms` → `build_floor_slabs` → `resolve_door_positions`  
   - **Critical Missing Step**: `extrude_walls` → `cut_openings` (needed for `walls_with_openings`)  

3. **Publication Conditions**:  
   - All required outputs (`floor_slabs`, `walls_with_openings`, `door_positions`) must be confirmed in inventory.  
   - **Observation**: Trajectory **R09** failed at step 6 (`publish`) because `walls_with_openings` was not generated (no `extrude_walls` or `cut_openings` executed).  

**Applicability**  
- This rule applies to work orders requiring `complete_model` with room floors and walls with openings.  
- **Untested Possibility**: Could `wall_footprints` (not in starting_stock) bypass `extrude_walls`? Unlikely, as `extrude_walls` explicitly produces `wall_solids`, a prerequisite for `cut_openings`.  

**Unresolved Cases**  
- No evidence confirms whether `wall_footprints` or alternative workflows could substitute for `extrude_walls` → `cut_openings`.  
- The trajectory does not test if `publish` would succeed after completing the missing wall-processing steps.  

**Cited Evidence**  
- Trajectory **R09** (steps 1–6): `walls_with_openings` absent despite `floor_slabs` and `door_positions` present.  
- `process_score` stagnated at 0.555 after step 5, indicating incomplete fulfillment of deliverable requirements.
