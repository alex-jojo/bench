---
name: dependency-fp12-r10
description: |
  Provisional Skill: Floor-Plan Assembly Sequence with Door Position Reuse
---

### Provisional Skill: Floor-Plan Assembly Sequence  
**Supported Rules**:  
1. **Wall Network Foundation**: `weld_endpoints` must precede `extrude_walls` and `trace_rooms` to establish a coherent wall network (`wall_network`).  
2. **Room Boundaries**: `trace_rooms` requires `wall_network` and `split_axes` to define room boundaries (`room_boundaries`).  
3. **Structural Layers**: `build_floor_slabs` and `build_wall_footprints` must occur before `extrude_walls` to generate foundational geometry (`floor_slabs`, `wall_footprints`, `wall_solids`).  
4. **Door Integration**: [reuse skill: resolve-door-positions | when: wall_network and room_boundaries are established | provides: door_positions for openings]  
   - `resolve_door_positions` (using `door_positions`) and `cut_openings` depend on `wall_solids` to modify walls with openings (`walls_with_openings`).  
5. **Final Publication**: `publish` requires all artifacts (`assembled_plan`, `floor_slabs`, `walls_with_openings`, `room_boundaries`, `metric_mosaic`) to be present in the inventory.  

**Applicability**: Valid when starting stock includes `assembled_plan`, `metric_mosaic`, `source_sheets`, `split_axes`, and `wall_axes`.  

**Unresolved Cases**:  
- **Alternative Order**: Could `split_intersections` or `calibrate_east_sheet` be interleaved without disrupting the sequence? The trajectory does not test this.  
- **Redundancy**: Is `metric_mosaic` strictly necessary for `assembled_plan` calibration, or could it be omitted? The evidence does not address this.  

**Observations**:  
- Trajectory R10 successfully completes the task by following the above steps, confirming the sequence’s validity under the given conditions.  
- No irreversible failures occurred, but the example does not rule out other valid sequences (e.g., parallel processing of calibration steps).  

**Caveat**: This skill is provisional and applies only to the observed instance. Other configurations or constraints may alter the required order.
