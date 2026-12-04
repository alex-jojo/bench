---
name: dependency-fp04-r19
description: |
  Provisional Skill: Wall Model Assembly for Scheduled Openings
---

### Provisional Skill: Wall Model Assembly for Scheduled Openings  
**Instance:** FP04 (Trajectory R19)  

**Supported Rules:**  
- To deliver `walls_with_openings`, the sequence **`build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings`** is sufficient when starting stock includes `assembled_plan`, `wall_axes`, `wall_network`, and `split_axes`.  
- Preprocessing steps like `stitch_sheets` or `calibrate_*` are unnecessary here, as `assembled_plan` and `metric_mosaic` are already present in starting_stock.  

**Applicability:**  
- This applies when the required output is `walls_with_openings` and the starting inventory includes wall network data (`wall_network`, `split_axes`, etc.).  

**Unresolved Cases:**  
- **Untested:** Whether alternative sequences (e.g., reordering `resolve_door_positions` and `extrude_walls`) or partial reuse of `wall_footprints` from starting_stock would work.  
- **Evidence Rules Out:** The need to recalibrate fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) or stitch sheets (`stitch_sheets`) in this specific case, as `assembled_plan` is already available.  

**Observations:**  
- Trajectory R19 successfully used the above sequence with 4 processing calls (excluding inspection).  
- The presence of `wall_network` and `split_axes` in starting_stock bypassed earlier steps like `extract_wall_axes` or `weld_endpoints`.  

**Note:** This rule is provisional and context-dependent. Other instances may require different preprocessing or calibration steps.
