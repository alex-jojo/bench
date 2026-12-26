---
name: dependency-fp04-r01
description: |
  Provisional Skill: Door Position Resolution Workflow
---

### Provisional Skill: Door Position Resolution Workflow

**Supported Rules**  
1. **Calibrate Assembled Plan First**: `calibrate_mosaic` must precede wall-axis extraction (`extract_wall_axes`) to ensure metric consistency.  
2. **Axis Processing Sequence**:  
   - `extract_wall_axes` → `split_intersections` → `weld_endpoints` (creates `wall_network`).  
   - `trace_rooms` requires `wall_network` to define room boundaries.  
3. **Door Position Dependency**: `resolve_door_positions` needs `room_boundaries` (from `trace_rooms`) and `assembled_plan` (from starting_stock).  

**Applicability**  
- This sequence was validated in trajectory **R01** for target "Door-position table."  
- All steps were executed without voiding the candidate, confirming the workflow's validity for this deliverable.  

**Unresolved Cases**  
- **Untested Possibility**: Whether `calibrate_east_sheet`/`calibrate_west_sheet` could substitute for `calibrate_mosaic` if `assembled_plan` were absent.  
- **Evidence Rules Out**: No need for `build_wall_footprints`, `extrude_walls`, or `cut_openings` for this task, as they are unrelated to door-position derivation.  

**Alternative Explanations**  
- The `assembled_plan` in starting_stock may have implicitly included calibrated metrics, bypassing separate fragment calibration.  
- `resolve_door_positions` might accept `wall_axes` directly, but trajectory R01 required `room_boundaries` as an intermediate.  

**Cited Trajectory**: R01 (steps 1–7, outcome: `task_success`).
