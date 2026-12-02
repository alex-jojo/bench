---
name: dependency-fp01-r11
description: |
  Skill: Wall Openings Require Extrusion and Cutting
---

### Skill: Wall Openings Require Extrusion and Cutting  
**Supported Rules:**  
1. **Extrusion Precedes Openings:** To produce `walls_with_openings`, the intermediate output `wall_solids` must first be generated via `extrude_walls`.  
2. **Calibration and Stitching Are Independent:** Calibrating fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) and stitching sheets (`stitch_sheets`) are part of plan assembly and do not contribute to wall solids or openings.  

**Applicability:**  
- **Required for Success:** The trajectory failed because `walls_with_openings` was missing. This output depends on `extrude_walls` and `cut_openings`, which were not executed.  
- **Order Matters:** `extrude_walls` must precede `cut_openings` (as `cut_openings` requires `wall_solids` as input).  

**Unresolved Cases:**  
- **Alternative Path:** If `wall_solids` were already present in `starting_stock`, `cut_openings` could be applied directly. However, the evidence shows `wall_solids` was not available.  
- **Untested Possibility:** Could `resolve_door_positions` or `split_intersections` indirectly enable openings? No, as these tools handle door placement or axis splitting, not wall modification.  

**Citation:**  
- Trajectory `R11` (FP01) failed due to missing `walls_with_openings` (step 4). The available outputs after step 3 included only `assembled_plan`, `east_metric`, `source_sheets`, and `west_metric`, excluding `wall_solids` and `cut_openings`.  

**Action Guidance:**  
Ensure `extrude_walls` and `cut_openings` are executed before submission. Verify `wall_solids` exists in inventory before applying `cut_openings`.
