---
name: dependency-fp05-r04
description: |
  Provisional Skill: Wall Openings Require Extrusion, Wall Network Construction, and Door Positioning
---

### Provisional Skill: Wall Openings Require Extrusion, Wall Network Construction, and Door Positioning

**Supported Rule**:  
To produce `walls_with_openings`, the workflow must first generate `wall_solids` via `extrude_walls`, then construct a `wall_network` using `construct-wall-network`, and finally resolve `door_positions` via `resolve_door_positions`. These are prerequisites for `cut_openings`, which directly creates the required output.  

**Applicability**:  
This rule applies when the target deliverable is `walls_with_openings` and the inventory includes `door_positions` (from `resolve_door_positions`) but lacks `wall_solids` or `wall_network`. It is critical in scenarios where `cut_openings` is the final step, as demonstrated in trajectory R04.  

**Unresolved Cases**:  
- **Alternative Path**: Could `cut_openings` be applied to non-extruded walls (e.g., `wall_footprints`) or without a `wall_network`? The evidence rules this out, as `wall_solids` and `wall_network` are explicitly required for openings.  
- **Redundant Steps**: Steps like `trace_rooms` or `build_floor_slabs` (performed in R04) do not contribute to the required output and may be distractions. However, their inclusion does not invalidate the core dependency on `extrude_walls`, `construct-wall-network`, and `resolve_door_positions`.  

**Observations from R04**:  
- The trajectory failed to execute `extrude_walls` or `construct-wall-network`, leaving `wall_solids` and `wall_network` missing. Without these, `cut_openings` could not proceed, resulting in a rejected publication.  
- `resolve_door_positions` was completed, but its output alone is insufficient without the foundational `wall_network`.  
- The sequence of steps (e.g., `trace_rooms`, `build_floor_slabs`) does not align with the required dependency chain for `walls_with_openings`.  

**Conclusion**:  
The evidence confirms that `extrude_walls`, `construct-wall-network`, and `resolve_door_positions` are prerequisites for `cut_openings`. Other steps in the trajectory (e.g., `trace_rooms`, `build_floor_slabs`) are unrelated to the target deliverable and do not mitigate the missing dependencies. This rule is provisional but strongly supported by the failure in R04.

[reuse skill: construct-wall-network | when: wall_network is missing | provides: wall_network]
