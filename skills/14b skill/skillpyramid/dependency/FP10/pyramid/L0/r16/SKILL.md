---
name: dependency-fp10-r16
description: |
  Provisional Skill: Wall Model Assembly
---

### Provisional Skill: Wall Model Assembly

**Supported Rules:**
- To deliver `walls_with_openings`, the sequence **`extrude_walls` → `cut_openings`** is required after establishing `wall_network` and `door_positions`.  
- `build_wall_footprints` alone is insufficient for final wall solids; `extrude_walls` must be used to generate `wall_solids` (confirmed by rejected publication in R16, where `walls_with_openings` was absent despite `wall_footprints`).  
- `resolve_door_positions` must precede `cut_openings` to align openings with model coordinates (observed in R16 steps 4–8).  

**Applicability:**  
This applies to work orders targeting `walls_with_openings` when `wall_network` and `door_positions` are confirmed.  

**Unresolved Cases:**  
- Alternative paths (e.g., bypassing `extrude_walls` via direct modification of `wall_footprints`) are untested.  
- Whether `metric_mosaic` or `assembled_plan` influences `cut_openings` remains unspecified.  

**Cited Evidence:**  
- Trajectory R16: Publication failed due to missing `walls_with_openings`, despite completing `build_wall_footprints` (step 7).  
- `extrude_walls` and `cut_openings` were not executed in R16, confirming their necessity for the deliverable.
