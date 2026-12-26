---
name: dependency-fp11-r14
description: |
  Provisional Skill: Floor-Plan Model Assembly
---

### Provisional Skill: Floor-Plan Model Assembly

**Supported Rules**  
1. **Room Boundaries First**: `trace_rooms` must precede `build_floor_slabs` (Observed in R14: `room_boundaries` was required to generate `floor_slabs`).  
2. **Wall Footprints → Solids**: `build_wall_footprints` → `extrude_walls` (Observed in R14: `wall_footprints` enabled `wall_solids` creation).  
3. **Door Positions Precede Cuts**: `resolve_door_positions` → `cut_openings` (Observed in R14: `door_positions` were required to cut openings into `wall_solids`).  
4. **Publish When Complete**: Submission (`publish`) is valid only when `floor_slabs` and `walls_with_openings` are confirmed (Observed in R14: Final `publish` succeeded after all required outputs were present).  

**Applicability**  
- Starting from `assembled_plan`, `trace_rooms` and `build_floor_slabs` are mandatory for floor delivery.  
- Wall assembly requires `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings`.  
- Independent steps (e.g., `inspect`, `stitch_sheets`) are unnecessary here, as `assembled_plan` was already in starting_stock.  

**Unresolved Cases**  
- **Untested Flexibility**: Could `extrude_walls` be deferred until after `cut_openings`? Evidence does not rule this out, but R14 followed the sequence above.  
- **Alternative Calibrations**: `calibrate_mosaic` was unused here, but its necessity depends on whether `metric_mosaic` is required for publication (not confirmed in this case).  

**Trajectory Evidence**  
- R14 confirmed the sequence: `trace_rooms` → `build_floor_slabs` → `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` → `publish`.  
- No evidence supports skipping `trace_rooms` or `build_wall_footprints` for this deliverable.
