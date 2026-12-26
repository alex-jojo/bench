---
name: dependency-fp05-r06
description: |
  Provisional Skill: Wall Model Construction Workflow
---

### Provisional Skill: Wall Model Construction Workflow

**Supported Rules:**
- To deliver `walls_with_openings`, the sequence **extract_wall_axes → [reuse skill: wall-network-construction | when: wall axes extracted | provides: connected wall network] → build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings** is required.  
- `cut_openings` depends on `door_positions` (from `resolve_door_positions`) and `wall_solids` (from `extrude_walls`).  
- `extrude_walls` requires `wall_footprints` (from `build_wall_footprints`), which depends on `wall_network` (from `wall-network-construction`).  

**Applicability:**  
This workflow applies when starting with `assembled_plan`, `east_metric`, `west_metric`, and `source_sheets` (as in trajectory R06). It assumes no need for `stitch_sheets` or `calibrate_mosaic` since the required fragments are already calibrated.  

**Unresolved Cases:**  
- Untested: Could `resolve_door_positions` or `build_wall_footprints` be reordered? The evidence does not rule this out.  
- Untested: Are intermediate outputs like `wall_network` or `split_axes` reusable in alternative workflows? Not confirmed here.  

**Observations from R06:**  
- All steps in the sequence completed successfully, confirming dependency order.  
- `publish` was valid after `walls_with_openings` was confirmed in inventory.  

**Evidence-Ruled-Out Possibilities:**  
- Repeating completed steps (e.g., re-running `extract_wall_axes`) would void the candidate.  
- Skipping steps like `split_intersections` or `weld_endpoints` would leave dependencies unmet for `extrude_walls`.  

**Alternative Explanations:**  
- If `assembled_plan` were missing, `stitch_sheets` might be required first.  
- If `door_positions` were precomputed, `resolve_door_positions` could be skipped.
