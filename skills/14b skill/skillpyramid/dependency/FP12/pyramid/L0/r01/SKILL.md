---
name: dependency-fp12-r01
description: |
  Provisional Skill: Door Position Resolution Workflow
---

### Provisional Skill: Door Position Resolution Workflow

**Supported Rules**  
1. **Calibration Prerequisite**: To process the assembled plan, calibrate the mosaic (`calibrate_mosaic`) must first be executed. This generates `metric_mosaic`, which is required for subsequent wall-axis extraction.  
   - *Applicability*: Confirmed in trajectory R01, where `calibrate_mosaic` was the first step.  
   - *Unresolved*: Whether `metric_mosaic` is strictly necessary if `assembled_plan` is already calibrated (not tested here).  

2. **Wall Network Dependency**: `resolve_door_positions` requires prior completion of:  
   - `split_axes` (via `split_intersections` on `wall_axes`),  
   - `wall_network` (via `weld_endpoints` on `split_axes`),  
   - `room_boundaries` (via `trace_rooms`).  
   - *Applicability*: Trajectory R01 successfully resolved door positions after these steps.  
   - *Unresolved*: Whether `room_boundaries` is strictly required for door positioning (not explicitly tested here).  

3. **Submission Condition**: Use `publish` only when `door_positions` is in the inventory.  
   - *Applicability*: Trajectory R01 submitted successfully after `resolve_door_positions` generated `door_positions`.  

**Untested Possibilities**  
- Could `calibrate_east_sheet`/`calibrate_west_sheet` replace `calibrate_mosaic` if source sheets are uncalibrated?  
- Might `resolve_door_positions` bypass `trace_rooms` if room boundaries are inferred from `wall_network` alone?  

**Evidence-Ruled-Out Cases**  
- Repeating prior steps (e.g., re-running `calibrate_mosaic`) voids the candidate (trajectory R01 did not attempt this).  
- Publishing without `door_positions` is invalid (trajectory R01 only published after confirming its presence).  

**Trajectory Reference**  
- *R01* confirmed the sequence: `calibrate_mosaic` → `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms` → `resolve_door_positions` → `publish`.  

**Alternative Explanations**  
- The order of `split_intersections` and `weld_endpoints` might be flexible if wall-axis topology is pre-validated.  
- `metric_mosaic` might be a byproduct of `calibrate_mosaic` rather than a direct input for later steps.
