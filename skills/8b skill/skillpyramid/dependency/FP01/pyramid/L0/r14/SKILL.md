---
name: dependency-fp01-r14
description: |
  Skill: Sequential Processing for Walls with Openings
---

### Skill: Sequential Processing for Walls with Openings  
**Supported Rules**:  
1. **Dependent Order**: To produce `walls_with_openings`, the following steps must be executed in sequence:  
   - `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings`.  
   - This sequence ensures wall axes are structured, endpoints are joined into a network, footprints are built, walls are extruded, door positions are resolved, and openings are cut.  

2. **Inventory Dependency**: Starting stock (`assembled_plan`, `east_metric`, `source_sheets`, `west_metric`) enables calibration and assembly but does not directly contribute to `walls_with_openings`. Intermediate outputs (e.g., `wall_network`, `wall_solids`, `door_positions`) are critical for final processing.  

**Unresolved Cases**:  
- **Alternative Paths**: Could `resolve_door_positions` be executed before `extrude_walls`? The evidence rules this out, as `wall_solids` (required for `cut_openings`) depend on `extrude_walls`.  
- **Tool Redundancy**: Is `build_wall_footprints` always necessary? The trajectory assumes it is, but a different workflow might bypass it if footprints are derived elsewhere.  

**Observations**:  
- Trajectory R14 successfully completes all steps, confirming the sequence’s validity.  
- `cut_openings` (step 7) directly produces the target output `walls_with_openings`, confirming it is the final required action.  

**Caveats**:  
- A single successful trajectory does not confirm this sequence is universally optimal. Other workflows might exist under different constraints (e.g., pre-existing wall solids).  
- The reliance on `resolve_door_positions` assumes scheduled openings are defined in the model; alternative scenarios with implicit door placement might differ.
