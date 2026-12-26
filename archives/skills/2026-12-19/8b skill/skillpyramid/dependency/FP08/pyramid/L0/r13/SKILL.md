---
name: dependency-fp08-r13
description: |
  Skill: Sequential Processing for Complete Model Assembly
---

### Skill: Sequential Processing for Complete Model Assembly  
**Supported Rules:**  
1. **Wall Network Foundation:** `weld_endpoints` must precede wall-related operations (e.g., `extrude_walls`, `build_wall_footprints`) to ensure a unified wall network.  
2. **Wall Extrusion Dependency:** `extrude_walls` requires `wall_footprints` and `wall_network` as inputs, establishing full-height wall solids.  
3. **Room Boundaries After Walls:** `trace_rooms` depends on `wall_solids` to identify enclosed spaces.  
4. **Door Openings Integration:** `cut_openings` necessitates both `walls_with_openings` (from `resolve_door_positions`) and `wall_solids` to finalize wall openings.  
5. **Final Publication Condition:** `publish` is valid only when `floor_slabs`, `walls_with_openings`, and `room_boundaries` are present.  

**Applicability:**  
This sequence applies to cases where the starting_stock includes `assembled_plan`, `metric_mosaic`, `source_sheets`, `split_axes`, and `wall_axes`.  

**Unresolved Cases:**  
- Alternative orderings (e.g., building floors before walls) may fail due to missing dependencies.  
- If `wall_footprints` or `wall_network` are absent, subsequent steps like `extrude_walls` cannot proceed.  

**Cited Evidence:**  
Trajectory R13 successfully completed the task by following this sequence, validating the dependency chain. No irreversible failures occurred, confirming the rules hold for this instance.
