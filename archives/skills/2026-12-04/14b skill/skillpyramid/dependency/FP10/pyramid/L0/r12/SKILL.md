---
name: dependency-fp10-r12
description: |
  Provisional Skill: Wall Opening Workflow
---

### Provisional Skill: Wall Opening Workflow

**Supported Rule:**  
To deliver `walls_with_openings`, execute the sequence:  
1. `build_wall_footprints` (requires no prior output in this case)  
2. `extrude_walls` (requires `wall_footprints`)  
3. `cut_openings` (requires `wall_solids` from `extrude_walls`)  

**Applicability:**  
This sequence was confirmed in trajectory **R12** where:  
- `build_wall_footprints` generated `wall_footprints` (needed for `extrude_walls`).  
- `extrude_walls` produced `wall_solids` (needed for `cut_openings`).  
- `cut_openings` directly yielded the required `walls_with_openings`.  

**Observations:**  
- Starting stock included `assembled_plan`, `door_positions`, and `wall_network`, but `wall_footprints` was missing and needed explicit construction.  
- The workflow assumes `wall_footprints` is not pre-supplied; if it were available, `build_wall_footprints` could be skipped.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Untested:** Could `trace_rooms` or `split_intersections` be omitted if `room_boundaries` or `split_axes` are already in starting stock? (Not evaluated here.)  
- **Ruled Out:** Reusing incomplete wall data (e.g., skipping `extrude_walls`) would fail to produce `wall_solids`, which is required for `cut_openings`.  

**Note:** This rule applies to this instance but may require adjustment if starting stock varies. Alternative paths (e.g., reusing existing `wall_solids`) remain untested.
