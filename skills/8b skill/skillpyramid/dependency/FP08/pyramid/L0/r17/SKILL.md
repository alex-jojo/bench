---
name: dependency-fp08-r17
description: |
  Provisional Skill: **Cut Openings After Extruding Walls**
---

### Provisional Skill: **Cut Openings After Extruding Walls**  
**Applicability**: When the target deliverable requires `walls_with_openings`, ensure `cut_openings` is executed after `extrude_walls` to produce the required output.  

**Observations**:  
- In trajectory **R17**, the sequence reached `wall_solids` (via `extrude_walls`) but omitted `cut_openings`, leaving the required `walls_with_openings` unproduced.  
- The final `publish` step failed due to missing `walls_with_openings`, confirming that this step is critical for the deliverable.  

**Untested Possibility**:  
- Could alternative steps (e.g., `resolve_door_positions` or `trace_rooms`) indirectly enable openings?  
- **Evidence Rules Out**: No tool besides `cut_openings` produces `walls_with_openings`, and the deliverable explicitly requires it.  

**Alternative Explanations**:  
- If `cut_openings` is unavailable or invalid, other workflows might be needed, but this trajectory does not test such cases.  
- The sequence up to `extrude_walls` is valid but incomplete without the final cutting step.  

**Rule**:  
If `wall_solids` is present and `walls_with_openings` is required, execute `cut_openings` next. This step is necessary but not sufficient on its own; ensure all prior dependencies (e.g., `wall_axes`, `wall_network`) are already fulfilled.  

**Caveat**: This skill applies to this instance but does not generalize to all scenarios where `walls_with_openings` might be derived differently.
