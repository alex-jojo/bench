---
name: dependency-fp01-r17
description: |
  Wall Model Construction with Openings (with plan preparation reuse)
---

### Wall Model Construction with Openings (with plan preparation reuse)

**Supported Rule**:  
To deliver `walls_with_openings`, the workflow must include:  
1. [reuse skill: plan-preparation-workflow | when: plan calibration needed | provides: assembled_plan, split_axes, wall_network, room_boundaries]  
2. **Build wall footprints** (`build_wall_footprints` → `wall_footprints`)  
3. **Extrude walls** (`extrude_walls` → `wall_solids`)  
4. **Resolve door positions** (`resolve_door_positions` → `door_positions`)  
5. **Cut openings** (`cut_openings` → `walls_with_openings`)  

**Applicability**:  
- The trajectory (R17) failed publication because `walls_with_openings` was never produced.  
- Previously, steps like `calibrate_west_sheet`, `stitch_sheets`, `extract_wall_axes`, and `split_intersections` generated intermediate outputs but did not address wall construction or openings.  
- Starting stock included `east_metric` and `source_sheets`, but `wall_footprints` (required for extrusion) was missing.  

**Untested Possibility**:  
- If `plan-preparation-workflow` is executed first to generate `wall_network`, followed by `build_wall_footprints`, `extrude_walls`, and `resolve_door_positions`, `cut_openings` might succeed.  

**Evidence-Ruled-Out Cases**:  
- Calibration steps (`calibrate_west_sheet`, `stitch_sheets`) alone cannot fulfill the deliverable.  
- Axis extraction (`extract_wall_axes`, `split_intersections`) does not contribute to `walls_with_openings`.  

**Alternative Explanations**:  
- The trajectory may have conflated plan calibration with wall modeling, but the required outputs for publication depend on wall solids and openings, not plan geometry.  

**Trajectory ID**: R17  
**Observation**: Publication failed due to missing `walls_with_openings` in inventory.
