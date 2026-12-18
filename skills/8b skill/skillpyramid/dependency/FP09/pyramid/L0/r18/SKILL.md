---
name: dependency-fp09-r18
description: |
  Provisional Skill: Sequential Processing for Complete Model Assembly
---

### Provisional Skill: Sequential Processing for Complete Model Assembly

**Supported Rules:**  
1. **Floor and Wall Construction Sequence:**  
   - `build_floor_slabs` must precede `build_wall_footprints` and `extrude_walls` to ensure floor slabs are available for subsequent wall operations.  
   - `extrude_walls` (generating `wall_solids`) must occur before `resolve_door_positions` and `cut_openings` to provide the necessary wall geometry for door placement and openings.  

2. **Door Integration Requirement:**  
   - `resolve_door_positions` (producing `door_positions`) is a prerequisite for `cut_openings` (producing `walls_with_openings`), as door positions define where openings are created.  

3. **Final Publication Dependency:**  
   - `publish` requires all intermediate outputs (`floor_slabs`, `wall_solids`, `walls_with_openings`, and `assembled_plan`) to be present in the inventory.  

**Applicability:**  
This sequence is valid for work orders with starting_stock including `assembled_plan`, `east_metric`, `room_boundaries`, `split_axes`, `wall_axes`, `wall_network`, and `west_metric`. It assumes the target deliverable (`complete_model`) requires fully constructed floors, walls with openings, and calibrated fragments.  

**Unresolved Cases:**  
- **Alternative Order of Wall Operations:**  
  - Could `split_intersections` or `weld_endpoints` be applied earlier to modify wall networks before extrusion? The trajectory does not test this, so it remains unverified.  
- **Exclusion of Wall Footprints:**  
  - The trajectory skips `build_wall_footprints` in favor of `wall_network` and `wall_axes`. Whether `wall_footprints` is redundant or optional depends on untested configurations.  

**Evidence-Based Exclusions:**  
- **No Reuse of Completed Tools:**  
  - Tools like `build_floor_slabs` and `extrude_walls` are single-use. Repeating them (e.g., rebuilding floors after walls) would void the candidate, as observed in the trajectory’s success.  
- **Calibration Independence:**  
  - `calibrate_east_sheet` and `calibrate_west_sheet` are not used in this workflow, indicating they are irrelevant for this instance’s target deliverable.  

**Caveats:**  
This skill applies to the specific instance (FP09, trajectory R18) and does not generalize to all scenarios. For example, workflows requiring `calibrate_mosaic` or `stitch_sheets` would differ.
