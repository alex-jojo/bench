---
name: dependency-fp07-r03
description: |
  Provisional Skill: Door Position Resolution Workflow
---

### Provisional Skill: Door Position Resolution Workflow

**Supported Rules**  
1. **Prerequisite Processing Chain**:  
   To generate `door_positions`, the following steps are required in sequence:  
   - Process `wall_axes` via `split_intersections` → `weld_endpoints` to produce `wall_network`.  
   - Use `build_wall_footprints` to create `wall_footprints`.  
   - Apply `trace_rooms` on `assembled_plan` and `wall_network` to derive `room_boundaries`.  
   - Finally, invoke `resolve_door_positions` to produce the target `door_positions`.  

2. **Inventory Dependencies**:  
   - Starting stock must include `assembled_plan`, `wall_axes`, and calibrated metrics (`east_metric`, `west_metric`).  
   - Intermediate outputs (`split_axes`, `wall_network`, `wall_footprints`, `room_boundaries`) must be confirmed in inventory before proceeding.  

3. **Submission Timing**:  
   - Use `publish` only when `door_positions` is explicitly listed in `available_outputs`.  

**Applicability**  
- This workflow applies to tasks requiring door-position tables from fragmented plans with pre-calibrated metrics.  
- Assumes `assembled_plan` is already stitched and validated (e.g., via `stitch_sheets`).  

**Unresolved Cases**  
- **Untested Possibility**: Could `resolve_door_positions` bypass `trace_rooms` if room boundaries are redundant? (Not ruled out by this trajectory.)  
- **Evidence-Ruled-Out**: Direct calibration of `assembled_plan` (via `calibrate_mosaic`) is unnecessary here, as `assembled_plan` was already in starting_stock.  

**Cited Trajectory**  
- **ID**: R03  
- **Observations**: Steps 1–5 confirm the processing chain leading to `door_positions`; step 6 validates submission.
