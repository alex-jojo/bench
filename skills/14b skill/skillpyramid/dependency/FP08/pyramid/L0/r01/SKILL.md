---
name: dependency-fp08-r01
description: |
  Provisional Skill: Door Position Resolution Workflow
---

### Provisional Skill: Door Position Resolution Workflow

**Supported Rule:**  
To deliver scheduled door positions in model coordinates (`door_positions`), the following sequence is required:  
1. Calibrate the assembled plan (`calibrate_mosaic`) to establish metric alignment.  
2. Extract wall axes (`extract_wall_axes`) and split intersections (`split_intersections`) to define structural geometry.  
3. Weld endpoints into a connected wall network (`weld_endpoints`) and generate wall footprints (`build_wall_footprints`).  
4. Trace enclosed rooms (`trace_rooms`) to contextualize openings.  
5. Resolve door positions (`resolve_door_positions`) using the processed geometry.  

**Applicability:**  
This workflow applies when the starting inventory includes `assembled_plan` (from prior sheet stitching) and `source_sheets`, with no need for fragment-specific calibration (`calibrate_east_sheet`/`calibrate_west_sheet`). The sequence assumes `metric_mosaic` (from `calibrate_mosaic`) is sufficient for alignment.  

**Unresolved Cases:**  
- **Untested Possibility:** Could fragment calibration (`calibrate_east_sheet`, `calibrate_west_sheet`) be bypassed if `assembled_plan` is already metric-aligned?  
- **Evidence-Ruled Out:** Fragment calibration is unnecessary here, as `calibrate_mosaic` succeeded without prior east/west calibration.  

**Observations from Trajectory R01:**  
- `calibrate_mosaic` → `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `trace_rooms` → `resolve_door_positions` produced `door_positions` successfully.  
- No conflicts arose from reusing `assembled_plan` or intermediate outputs like `wall_network`.  

**Alternative Explanations Preserved:**  
- If `assembled_plan` required prior east/west calibration, this workflow might fail. However, this case did not require it.
