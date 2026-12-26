---
name: dependency-fp09-r01
description: |
  Provisional Skill: Door Position Calibration Workflow
---

### Provisional Skill: Door Position Calibration Workflow

**Supported Rule:**  
To deliver door positions in model coordinates (`door_positions`), the following sequence is required:  
1. **Calibrate west fragment** (`calibrate_west_sheet`) to produce `west_metric`.  
2. **Stitch fragments** (`stitch_sheets`) using `east_metric` (already in starting_stock) and `west_metric` to create `assembled_plan`.  
3. **Extract wall axes** (`extract_wall_axes`) from the plan.  
4. **Split axes at intersections** (`split_intersections`).  
5. **Weld endpoints** (`weld_endpoints`) to form a connected `wall_network`.  
6. **Resolve door positions** (`resolve_door_positions`) to generate the target output.  
7. **Publish** once `door_positions` is confirmed in inventory.  

**Applicability:**  
This workflow was validated in trajectory **R01** (instance `FP09`), where all steps succeeded and publication was accepted. The sequence aligns with dependencies: `assembled_plan` (from stitching) is needed for axis extraction, and `wall_network` (from welding) is required for resolving door positions.  

**Unresolved Cases:**  
- **Untested possibility:** Could `calibrate_east_sheet` be skipped if `east_metric` is already present in starting_stock? (Not tested here, as `east_metric` was preloaded.)  
- **Evidence rules out:** Steps like `build_wall_footprints` or `extrude_walls` are unnecessary for this task, as they produce outputs unrelated to door positioning.  

**Alternative Explanations:**  
While this trajectory confirms the sequence, other orders (e.g., reordering `split_intersections` and `weld_endpoints`) might work if dependencies are met. However, this case establishes a confirmed path for door-position calibration.
