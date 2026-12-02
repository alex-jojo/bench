---
name: dependency-fp02-r04
description: |
  Skill: Completing the Floor-Plan Model
---

### Skill: Completing the Floor-Plan Model  
**Supported Rules**:  
1. **Extrude walls** (`extrude_walls`) and **cut openings** (`cut_openings`) are prerequisites for generating `walls_with_openings`, which is a required component of `complete_model`.  
2. **Floor slabs** (`floor_slabs`) must be built after tracing rooms (`trace_rooms`) to ensure spatial alignment.  
3. **Publication** (`publish`) requires all artifacts (`assembled_plan`, `door_positions`, `floor_slabs`, `walls_with_openings`, `room_boundaries`) to be present in the inventory.  

**Applicability**:  
- The trajectory failed because `walls_with_openings` was missing. This rules out the possibility of skipping `extrude_walls` or `cut_openings`.  
- `trace_rooms` and `build_floor_slabs` were executed, but `extrude_walls` and `cut_openings` were omitted, leaving gaps in the wall system.  

**Unresolved Cases**:  
- **Alternative pathway**: Could `walls_with_openings` be generated without `extrude_walls`? The tools require `wall_solids` as input for `cut_openings`, which depends on `extrude_walls`. Thus, this possibility is invalidated.  
- **Order dependency**: The sequence `trace_rooms → build_floor_slabs` was followed, but `extrude_walls` and `cut_openings` must precede `walls_with_openings`, which is critical for the final model.  

**Citation**: Trajectory `R04` (FP02) demonstrates that omitting `extrude_walls` and `cut_openings` leads to a rejected publication, confirming their necessity.
