---
name: dependency-fp07-r03
description: |
  Provisional Skill: Door Position Resolution via Wall Network and Axes
---

### Provisional Skill: Door Position Resolution via Wall Network and Axes  
**Supported Rules**:  
1. **Dependency Chain**: To resolve door positions (`door_positions`), the following must be completed in sequence:  
   - `split_intersections` (to create `split_axes`)  
   - `weld_endpoints` (to form `wall_network`)  
   - `build_wall_footprints` (to generate `wall_footprints`)  
   - `trace_rooms` (to derive `room_boundaries`)  
   - `resolve_door_positions` (final step producing output).  
   *This sequence aligns with the observed trajectory (R03) where each step’s output was a prerequisite for the next.*  

2. **Calibration Independence**: Calibrating fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) or stitching sheets (`stitch_sheets`) is **not required** for this task, as the starting stock already includes `assembled_plan` and `wall_axes`.  

**Unresolved Cases**:  
- **Alternative Order**: Could `trace_rooms` or `build_wall_footprints` be reordered without compromising the final output? The evidence does not test this, so the current sequence remains provisional.  
- **Tool Redundancy**: The `stitch_sheets` tool is unused here, but its absence does not invalidate the workflow since `assembled_plan` was already available.  

**Observations**:  
- The trajectory (R03) achieved success by strictly following the dependency chain, with each step incrementing the `process_score` by 1/5 (5 required operations).  
- The `resolve_door_positions` tool was validly applied after `wall_network` and `room_boundaries` were produced, confirming their necessity for locating openings.  

**Applicability**: This skill applies to tasks requiring door position tables where `assembled_plan`, `wall_axes`, and `source_sheets` are preexisting. It does not generalize to cases missing these inputs or requiring calibration steps.
