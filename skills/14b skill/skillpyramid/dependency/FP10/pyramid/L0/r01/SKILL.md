---
name: dependency-fp10-r01
description: |
  Provisional Skill: Door Position Resolution Workflow
---

### Provisional Skill: Door Position Resolution Workflow

**Supported Rule:**  
To deliver door positions in model coordinates, the workflow requires:  
1. Calibrating the assembled plan (`calibrate_mosaic`) to establish metric references.  
2. Extracting wall axes (`extract_wall_axes`) from the calibrated plan.  
3. Splitting axes at intersections (`split_intersections`) to refine wall geometry.  
4. Welding coincident endpoints into a connected wall network (`weld_endpoints`).  
5. Resolving door positions (`resolve_door_positions`) using the finalized wall network.  

**Applicability:**  
This sequence was successful in **trajectory R01** (observed in steps 1–5). The `door_positions` output was confirmed as available after step 5, enabling submission via `publish`.  

**Unresolved Cases:**  
- **Untested Possibility:** Could door positions be resolved without calibrating the mosaic (e.g., using raw `assembled_plan` or fragment calibrations like `calibrate_east_sheet`/`calibrate_west_sheet`)?  
- **Evidence-Ruled-Out Case:** Building wall footprints (`build_wall_footprints`) or extruding walls (`extrude_walls`) were unnecessary here, as the wall network was derived directly from axes processing.  

**Alternative Explanations:**  
The success of this workflow depends on the `assembled_plan` being fully calibrated and the wall axes being topologically complete. Other trajectories might require fragment-level calibrations or different axis-splitting strategies if intersections are undefined.  

**Cited Observations:**  
- Trajectory R01 steps 1–5 confirm the sequence `calibrate_mosaic → extract_wall_axes → split_intersections → weld_endpoints → resolve_door_positions` produces valid `door_positions`.  
- The `wall_network` (produced by `weld_endpoints`) is a prerequisite for `resolve_door_positions`, per step 5.
