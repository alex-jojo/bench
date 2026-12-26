---
name: dependency-fp08-r20
description: |
  Provisional Skill: Sequential Processing for Complete Model Assembly
---

### Provisional Skill: Sequential Processing for Complete Model Assembly  
**Supported Rules**:  
1. **Floor Slabs First**: `build_floor_slabs` must precede wall extrusion to establish foundational elements.  
2. **Wall Extrusion Before Openings**: `extrude_walls` generates `wall_solids`, which are prerequisites for `cut_openings`.  
3. **Door Position Resolution**: `resolve_door_positions` must occur before `cut_openings` to define opening locations.  
4. **Publication Dependency**: `publish` requires all artifacts (`floor_slabs`, `wall_solids`, `walls_with_openings`, `assembled_plan`, etc.) to be present.  

**Observations Establish**:  
- The trajectory successfully completes all required operations in the order: `build_floor_slabs` → `extrude_walls` → `resolve_door_positions` → `cut_openings` → `publish`.  
- The process score increments linearly (0.2 → 1.0), confirming each step was valid and contributed to the final deliverable.  
- The final `publish` action was accepted (`task_success`: `true`), validating the sequence as sufficient for the target output.  

**Untested Possibilities**:  
- **Calibration Steps**: The trajectory omitted `calibrate_east_sheet`, `calibrate_west_sheet`, and `stitch_sheets`, which were not required since `assembled_plan` and `metric_mosaic` were already in the starting stock. This suggests calibration may be context-dependent.  
- **Alternative Ordering**: Could `resolve_door_positions` be performed after `cut_openings`? The evidence rules this out here, as `cut_openings` depends on door positions.  

**Unresolved Cases**:  
- The role of `split_intersections` or `extract_wall_axes` is untested in this instance, as they were not used. Their necessity depends on whether wall networks or axes require splitting/extracting.  
- The absence of `calibrate_mosaic` implies that metric calibration might not be mandatory if `metric_mosaic` is already available.  

**Applicability**: This skill applies to workflows where the starting stock includes `assembled_plan`, `metric_mosaic`, and `wall_network`, and where door openings are defined via resolved positions. It does not establish universal rules, as other trajectories may require calibration or different step orders.
