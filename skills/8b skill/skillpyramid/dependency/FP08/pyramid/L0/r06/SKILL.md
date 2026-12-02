---
name: dependency-fp08-r06
description: |
  Provisional Skill: Wall Openings Require Prior Wall Extrusion and Door Positioning
---

### Provisional Skill: Wall Openings Require Prior Wall Extrusion and Door Positioning

**Supported Rules:**  
To produce `walls_with_openings`, the following steps must be completed in sequence:  
1. **Extrude walls** to generate `wall_solids` (via `extrude_walls`).  
2. **Resolve door positions** to determine `door_positions` (via `resolve_door_positions`).  
3. **Cut openings** using `cut_openings`, which requires both `wall_solids` and `door_positions`.  

**Applicability:**  
This sequence is necessary when the target deliverable explicitly requires walls with scheduled openings. The trajectory `R06` failed to execute these steps, leaving `walls_with_openings` unproduced.  

**Unresolved Cases:**  
- The failure of `trace_rooms` in `R06` does not directly affect the production of `walls_with_openings`, suggesting alternative dependencies (e.g., room boundaries might be unrelated to openings).  
- The absence of `wall_solids` in the inventory confirms that `extrude_walls` was not executed, which is critical for subsequent steps.  

**Evidence-Ruled Out:**  
- `trace_rooms` is not a prerequisite for `walls_with_openings` in this instance.  
- The failure to produce `walls_with_openings` is not due to `trace_rooms` but to missing prior steps.  

**Alternative Explanations:**  
- If `wall_solids` were already present in `starting_stock`, `extrude_walls` might be skipped. However, `starting_stock` only includes `source_sheets`, so this is not applicable here.  
- The need for `door_positions` could vary depending on whether openings are pre-defined or require manual resolution.  

**Citation:**  
Trajectory `R06` (step 6) failed to produce `walls_with_openings` due to missing steps, confirming the necessity of the outlined sequence.
