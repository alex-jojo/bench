---
name: dependency-fp07-r04
description: |
  Provisional Skill:
---

### Provisional Skill:  
**Rule:** To produce `walls_with_openings`, the sequence `extrude_walls` → `resolve_door_positions` → `cut_openings` is required.  

**Applicability:** This rule applies when the target deliverable is `walls_with_openings`, and the inventory includes `wall_footprints` (to enable `extrude_walls`) and no prior `walls_with_openings` (to avoid redundancy).  

**Observations:**  
- In trajectory R04, `walls_with_openings` was never generated. The steps executed (`trace_rooms`, `build_floor_slabs`, `resolve_door_positions`, `publish`) omitted `extrude_walls` and `cut_openings`, which are prerequisites for the target output.  
- The `resolve_door_positions` step produced `door_positions`, but without `wall_solids` (from `extrude_walls`), `cut_openings` could not proceed.  
- The `publish` step failed because `walls_with_openings` was absent from the inventory.  

**Untested Possibility:**  
- Could `cut_openings` operate without `extrude_walls` (i.e., directly on `wall_footprints`)? The evidence does not confirm or refute this, as the trajectory did not attempt it.  

**Rule Exclusion:**  
- The trajectory rules out using `build_floor_slabs` or `trace_rooms` as direct pathways to `walls_with_openings`, as these steps did not contribute to the required output.  

**Alternative Explanations:**  
- If `wall_solids` were already present in the starting stock (not stated), `cut_openings` might have been viable. However, the starting stock lists `wall_footprints`, not `wall_solids`, implying `extrude_walls` is necessary.  
- The failure could also stem from insufficient work units or call limits, but the rejection was explicitly tied to missing outputs.  

**Citation:** Trajectory R04 (steps 1–4) demonstrates the necessity of `extrude_walls` and `cut_openings` for `walls_with_openings`, while excluding other steps.
