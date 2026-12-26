---
name: dependency-fp03-r19
description: |
  Provisional Skill: Completing a Floor-Plan Model
---

### Provisional Skill: Completing a Floor-Plan Model  
**Supported Rules:**  
1. **Wall Extrusion and Door Integration**: To achieve a complete model, wall footprints must be extruded into full-height wall solids (`extrude_walls` → `wall_solids`), and door openings must be resolved via `resolve_door_positions` and `cut_openings` to produce `walls_with_openings`.  
2. **Floor Slabs Requirement**: The `build_floor_slabs` tool is mandatory to fulfill the target deliverable of "room floors and walls."  
3. **Sequence Dependency**: The `publish` tool requires all intermediate outputs (`assembled_plan`, `wall_network`, `wall_solids`, `walls_with_openings`, `floor_slabs`) to be present in the inventory.  

**Observations from Trajectory R19:**  
- The trajectory failed at `publish` due to missing outputs: `wall_solids`, `walls_with_openings`, and `floor_slabs`.  
- Steps completed included `stitch_sheets`, `extract_wall_axes`, `split_intersections`, `weld_endpoints`, and `build_wall_footprints`, but critical steps like `extrude_walls`, `resolve_door_positions`, and `build_floor_slabs` were omitted.  

**Untested Possibility vs. Evidence-Ruled Out Cases:**  
- **Untested**: Could `build_wall_footprints` implicitly generate wall solids? The evidence rules this out, as `wall_solids` was not produced.  
- **Ruled Out**: The `publish` tool cannot accept partial outputs. The failure confirms that all required artifacts (e.g., `walls_with_openings`, `floor_slabs`) must be explicitly generated.  

**Alternative Explanations:**  
- The order of operations might allow parallel processing (e.g., calibrating sheets before extruding walls), but the trajectory’s linear approach omitted critical steps.  
- Missing `calibrate_mosaic` could affect alignment, but the `assembled_plan` was already created, suggesting calibration was sufficient.  

**Applicability**: This skill applies to instances where the starting stock includes `source_sheets` and `west_metric`, and the target requires integrated walls, floors, and door openings.
