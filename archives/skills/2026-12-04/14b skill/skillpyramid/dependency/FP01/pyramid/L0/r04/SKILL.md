---
name: dependency-fp01-r04
description: |
  Provisional Skill: **Extrude Walls Then Cut Openings for Final Output**
---

### Provisional Skill: **Extrude Walls Then Cut Openings for Final Output**

**Supported Rules:**  
- To produce `walls_with_openings`, the required sequence is:  
  `extrude_walls` (to generate `wall_solids`) → `cut_openings` (to produce `walls_with_openings`).  
- `resolve_door_positions` and `trace_rooms` are preparatory but not directly linked to the final output.  
- `build_floor_slabs` does not contribute to `walls_with_openings` (observed in **R04** step 3: publication failed despite `floor_slabs`).  

**Applicability:**  
- This rule applies when the deliverable is `walls_with_openings` and `wall_footprints` are present (as in **R04**).  
- `extrude_walls` must precede `cut_openings`; skipping it voids the candidate (as seen in **R04**).  

**Unresolved Cases:**  
- No evidence confirms whether `weld_endpoints` or `split_intersections` are required for `extrude_walls`.  
- Alternative paths (e.g., using `wall_network` directly) remain untested.  

**Observations from R04:**  
- Attempting to publish without `walls_with_openings` failed (step 4).  
- `floor_slabs` (produced in step 3) are irrelevant to the required output.  
- The evidence **rules out** `build_floor_slabs` as part of the critical path for `walls_with_openings`.  

**Untested Possibility:**  
- Whether `extrude_walls` requires prior processing like `weld_endpoints` (not in starting_stock for **R04**).
