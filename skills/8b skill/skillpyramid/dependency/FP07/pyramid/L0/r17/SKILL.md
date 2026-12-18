---
name: dependency-fp07-r17
description: |
  Provisional Skill:
---

### Provisional Skill:  
**Sequence for Walls with Openings**  
To produce `walls_with_openings`, the following steps must be executed in sequence:  
1. **Extrude walls** to generate `wall_solids` (via `extrude_walls`).  
2. **Resolve door positions** to determine opening locations (via `resolve_door_positions`).  
3. **Cut openings** in wall solids using resolved positions (via `cut_openings`).  

**Applicability**:  
This sequence is necessary when the target deliverable requires walls with scheduled openings. It assumes the availability of wall footprints (`wall_footprints`) or an assembled plan (`assembled_plan`) to derive wall solids.  

**Unresolved Cases**:  
- The trajectory **R17** failed to execute `extrude_walls` or `resolve_door_positions`, leaving `walls_with_openings` unproduced. This rules out premature publication (as in step 4 of R17).  
- Alternative explanations (e.g., `door_positions` already existing in starting_stock) are **invalidated** by the absence of `door_positions` in `available_outputs` after step 4.  
- The skill does **not** apply if openings are pre-defined in `wall_footprints` (e.g., via `build_wall_footprints`), but this scenario is untested.  

**Citation**:  
Trajectory R17’s failed publication (step 4) confirms that `walls_with_openings` is a prerequisite for submission, and its absence invalidates the deliverable.
