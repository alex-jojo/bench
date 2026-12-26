---
name: dependency-fp11-r17
description: |
  Provisional Skill: **Wall Openings Require Explicit Cutting**
---

### Provisional Skill: **Wall Openings Require Explicit Cutting**
**Applicability**: When the target deliverable is *walls_with_openings*, the sequence must include the `cut_openings` tool after establishing wall solids and door positions.  
**Observations**:  
- The trajectory (R17) completes steps up to `trace_rooms` and `build_floor_slabs` but never invokes `cut_openings`, which produces the required output.  
- The final `publish` fails because `walls_with_openings` is missing from the inventory.  
- Earlier steps like `weld_endpoints` and `trace_rooms` are unnecessary for the target, suggesting redundant processing.  

**Untested Possibility**:  
- The absence of `cut_openings` in the trajectory does not confirm it is always required (e.g., if openings are inferred from door positions).  
- The `build_floor_slabs` step may be irrelevant to the target, but its inclusion here does not invalidate its potential use in other contexts.  

**Rule**:  
If `walls_with_openings` is the required output, the missing step `cut_openings` must be executed after `resolve_door_positions` and `extrude_walls`.  
**Caveat**: This rule is provisional and untested in cases where openings are implicitly defined by other steps (e.g., `resolve_door_positions` alone).  

**Cited Trajectory**: R17 (publication rejected due to missing `walls_with_openings`).
