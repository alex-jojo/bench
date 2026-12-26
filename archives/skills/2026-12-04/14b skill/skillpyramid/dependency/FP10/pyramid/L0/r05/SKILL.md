---
name: dependency-fp10-r05
description: |
  Provisional Skill: Wall Opening Preparation Workflow
---

### Provisional Skill: Wall Opening Preparation Workflow

**Supported Rules:**  
- To deliver `walls_with_openings`, first generate `wall_solids` via `extrude_walls` after creating `wall_footprints` with `build_wall_footprints`.  
- Use `cut_openings` immediately after `wall_solids` is available to finalize the openings.  

**Applicability:**  
- This sequence is valid when `wall_footprints` (from starting_stock) can be extruded into `wall_solids`, and `door_positions` (from starting_stock) are already resolved for scheduled openings.  

**Observations from Trajectory R05:**  
- `build_wall_footprints` → `extrude_walls` → `cut_openings` successfully produced `walls_with_openings` (confirmed in step 3 observation).  
- The starting_stock included `door_positions`, ensuring `cut_openings` had valid input for scheduled openings.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled out:** Reordering `extrude_walls` before `build_wall_footprints` (as `wall_footprints` is a prerequisite for `extrude_walls`).  
- **Untested:** Whether alternative tools (e.g., `weld_endpoints` or `split_intersections`) could influence this workflow if `wall_network` or `split_axes` were modified.  

**Note:** This rule is provisional; other valid sequences may exist depending on starting_stock contents or tool dependencies not observed here.
