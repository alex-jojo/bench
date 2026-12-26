---
name: dependency-fp04-r17
description: |
  Provisional Skill: Wall Opening Preparation Workflow
---

### Provisional Skill: Wall Opening Preparation Workflow

**Supported Rule:**  
To deliver `walls_with_openings`, the required sequence is:  
1. **`extrude_walls`** → produces `wall_solids`  
2. **`resolve_door_positions`** → produces `door_positions` (pre-requisite for cutting openings)  
3. **`cut_openings`** → uses `wall_solids` + `door_positions` to produce `walls_with_openings`  

**Applicability:**  
- Observed in trajectory R17: `extrude_walls` (step 5) successfully generated `wall_solids`.  
- Missing `resolve_door_positions` (untested possibility) and `cut_openings` (required for deliverable).  
- Unnecessary step: `build_floor_slabs` (step 7) does not contribute to `walls_with_openings`.  

**Unresolved Cases:**  
- No evidence confirms whether `resolve_door_positions` depends on prior operations (e.g., `trace_rooms` or `wall_network`).  
- The failure to publish (step 8) was due to missing `walls_with_openings`, not resource exhaustion.  

**Cited Observations:**  
- Trajectory R17: `wall_solids` available after step 5, but `walls_with_openings` never produced.  
- `resolve_door_positions` was not executed, leaving its necessity untested.
