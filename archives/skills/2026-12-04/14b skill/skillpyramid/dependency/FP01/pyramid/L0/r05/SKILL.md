---
name: dependency-fp01-r05
description: |
  Provisional Skill: Wall Opening Preparation Workflow
---

### Provisional Skill: Wall Opening Preparation Workflow

**Supported Rules:**  
- To produce `walls_with_openings`, the sequence **`extrude_walls` → `resolve_door_positions` → `cut_openings`** is effective when starting from `wall_footprints` (already built) and `assembled_plan` (in starting_stock).  
- `cut_openings` requires both `wall_solids` (from `extrude_walls`) and `door_positions` (from `resolve_door_positions`).  
- Pre-existing outputs in `starting_stock` (e.g., `assembled_plan`, `split_axes`, `wall_network`) bypass earlier calibration/stitching steps.  

**Applicability:**  
- This workflow applies when `wall_footprints` and `assembled_plan` are available, and the target is `walls_with_openings`.  
- No need to rebuild `wall_footprints` or recalibrate fragments (e.g., `calibrate_east_sheet`) if they are already in starting_stock.  

**Unresolved Cases:**  
- **Untested possibility:** Could `resolve_door_positions` be deferred until after `cut_openings`? (Not ruled out by this trajectory.)  
- **Ruled out:** Reusing `wall_footprints` without `extrude_walls` would fail, as `cut_openings` requires `wall_solids`.  

**Evidence:**  
- Trajectory R05 successfully used this sequence (Steps 2–4).  
- `starting_stock` included `assembled_plan` and `wall_network`, avoiding redundant operations.  

**Alternative Explanations:**  
- Other paths (e.g., recalibrating fragments or re-extracting axes) might work but were not tested here.
