---
name: dependency-fp01-r01
description: |
  Provisional Skill: Door Position Resolution Dependency Chain
---

### Provisional Skill: Door Position Resolution Dependency Chain  
**Supported Rule**: To deliver `door_positions`, the sequence `calibrate_west_sheet → stitch_sheets → extract_wall_axes → split_intersections → weld_endpoints → resolve_door_positions` is required. This chain ensures wall network alignment and fragment calibration before door placement.  

**Applicability**: Valid for trajectories with starting_stock including `east_metric` and `source_sheets`, and requiring `door_positions` as the target.  

**Unresolved Cases**:  
- **Alternative Path**: If `wall_solids` or `wall_footprints` are present, could `cut_openings` precede `resolve_door_positions`? (Not tested here.)  
- **Excluded Possibility**: `build_floor_slabs` or `trace_rooms` are unused; their inclusion would not affect door position resolution in this context.  

**Citation**: Trajectory `R01` (FP01) confirms this sequence works under the given conditions. A single success does not validate universal applicability, but rules out alternative tool usage (e.g., `cut_openings`) for this deliverable.
