---
name: dependency-fp01-r01
description: |
  Provisional Skill: Door Position Resolution Workflow
---

### Provisional Skill: Door Position Resolution Workflow

**Supported Rule:**  
To resolve door positions in model coordinates (`door_positions`), the following sequence is required:  
1. Calibrate the west sheet (`calibrate_west_sheet`) to produce `west_metric`.  
2. Stitch sheets (`stitch_sheets`) to assemble `assembled_plan`.  
3. Extract wall axes (`extract_wall_axes`) to generate `wall_axes`.  
4. Split intersections (`split_intersections`) to create `split_axes`.  
5. Weld endpoints (`weld_endpoints`) to form `wall_network`.  
6. Resolve door positions (`resolve_door_positions`) using the processed geometry.  

**Applicability:**  
This workflow is confirmed by trajectory **R01**, where all steps were executed in this order, leading to successful publication of `door_positions`. The starting stock included `east_metric` and `source_sheets`, but calibration of the west sheet was explicitly required to proceed.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `calibrate_east_sheet` be omitted if `east_metric` is already in starting stock? The evidence does not confirm this.  
- **Evidence-Ruled-Out Possibility:** Skipping `stitch_sheets` or `weld_endpoints` would leave incomplete geometry, which the trajectory rules out as valid paths (observed failure risk in missing intermediate outputs).  

**Alternative Explanations Preserved:**  
- Reordering `split_intersections` and `weld_endpoints` might be possible if wall network topology is independent of axis splitting.  
- Direct use of `assembled_plan` without `wall_network` for door positioning is untested.  

**Cited Trajectory:** R01 (successful outcome).
