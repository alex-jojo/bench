---
name: dependency-fp05-r14
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The required output `walls_with_openings` is achieved by sequentially applying `split_intersections`, `weld_endpoints`, `build_wall_footprints`, `extrude_walls`, `resolve_door_positions`, and `cut_openings` in that order. This sequence ensures the wall network is properly constructed and openings are resolved before cutting.  

**Observations Establish:**  
- **Confirmed Conditions:**  
  - `split_intersections` (produces `split_axes`) is executed first, enabling axis splitting.  
  - `weld_endpoints` (produces `wall_network`) unifies wall endpoints.  
  - `build_wall_footprints` and `extrude_walls` generate foundational wall structures.  
  - `resolve_door_positions` (produces `door_positions`) locates openings in model coordinates.  
  - `cut_openings` (produces `walls_with_openings`) finalizes the deliverable.  
- **Resources:**  
  - Work units decrease by 1 per step, with no irreversible failures.  
  - `available_outputs` include all intermediate artifacts required for `cut_openings`.  

**Untested Possibility vs. Evidence:**  
- **Untested:** Alternative sequences (e.g., reordering `split_intersections` after `extrude_walls`) could theoretically work, but the trajectory’s success does not confirm this.  
- **Rules Out:** Skipping `resolve_door_positions` would prevent accurate opening placement, violating the `cut_openings` dependency.  

**Alternative Explanations:**  
- `split_intersections` might be redundant if `wall_network` already contains split axes.  
- `cut_openings` could theoretically use `wall_axes` directly, but the trajectory relies on `door_positions`.  

**Applicability:**  
This skill applies to work orders requiring wall openings to be cut, provided the starting stock includes `wall_axes` and `source_sheets`.
