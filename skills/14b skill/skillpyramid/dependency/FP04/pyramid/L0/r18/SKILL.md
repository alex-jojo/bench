---
name: dependency-fp04-r18
description: |
  Provisional Skill: **Construct Floor Slabs and Cut Wall Openings Post-Room Tracing**
---

### Provisional Skill: **Construct Floor Slabs and Cut Wall Openings Post-Room Tracing**

**Observations from Trajectory R18**  
- The `trace_rooms` operation generated `room_boundaries`, but the `publish` step failed because required outputs (`floor_slabs`, `walls_with_openings`) were absent.  
- The trajectory included `extrude_walls` (producing `wall_solids`) but omitted `cut_openings` (required for `walls_with_openings`) and `build_floor_slabs` (required for `floor_slabs`).  

**Supported Rules**  
1. **Post-trace_rooms Requirements**: To satisfy the `complete_model` target, `build_floor_slabs` and `cut_openings` must be executed after `trace_rooms` to ensure all deliverables (floors, walls with openings) are present.  
2. **Dependency Chain**: `cut_openings` requires `wall_solids` (produced by `extrude_walls`), which was completed in the trajectory.  

**Untested Possibilities**  
- Whether `build_floor_slabs` depends on `room_boundaries` (not ruled out; trajectory did not test this).  
- Whether `cut_openings` could be executed earlier (e.g., before `extrude_walls`)—evidence does not confirm or refute this.  

**Unresolved Cases**  
- The failure to publish might also involve missing calibration steps (e.g., `calibrate_east_sheet`, `calibrate_west_sheet`), but these were present in `starting_stock` as `metric_mosaic`.  

**Applicability**  
This skill applies to instances requiring `complete_model` with room floors and wall openings, assuming `wall_solids` and `room_boundaries` are already confirmed.
