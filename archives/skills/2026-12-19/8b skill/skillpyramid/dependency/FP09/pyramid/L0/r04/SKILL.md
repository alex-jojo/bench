---
name: dependency-fp09-r04
description: |
  Skill:
---

### Skill:  
**Provisional Rule:** To produce `walls_with_openings`, the operations `extrude_walls` and `cut_openings` must be executed in sequence, preceded by `stitch_sheets` and `resolve_door_positions`.  

**Applicability:**  
- **Established by Observations (Trajectory R04):**  
  - The trajectory failed to generate `walls_with_openings` before attempting publication.  
  - The inventory at step 3 included `wall_footprints`, `wall_network`, and `door_positions` but lacked `wall_solids` (required for `cut_openings`).  
  - The missing `wall_solids` (produced by `extrude_walls`) and absence of `cut_openings` directly invalidated the deliverable.  

**Untested Possibility:**  
- Could `cut_openings` operate on unextruded walls (e.g., `wall_footprints`)?  
  - **Evidence Rules Out:** The `cut_openings` tool explicitly requires wall solids (`wall_solids`), which were not present in the inventory.  

**Alternative Explanations:**  
- If `stitch_sheets` or `resolve_door_positions` were omitted, `cut_openings` might fail, but this is already accounted for in the required sequence.  
- The trajectory’s failure does not confirm or deny the necessity of `trace_rooms` or `build_floor_slabs` for the deliverable, as they are unrelated to wall openings.  

**Caveat:**  
A single trajectory cannot confirm that `extrude_walls` and `cut_openings` are *always* required. However, the absence of `wall_solids` and `walls_with_openings` in the inventory directly links the failure to unexecuted steps.
