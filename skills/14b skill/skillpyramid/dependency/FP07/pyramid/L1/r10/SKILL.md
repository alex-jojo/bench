---
name: dependency-fp07-r10
description: |
  Provisional Skill: Floor-Plan Model Assembly with Reused Wall Network Pipeline
---

### Provisional Skill: Floor-Plan Model Assembly with Reused Wall Network Pipeline

**Supported Rules**  
1. **Wall Processing Sequence**:  
   - `extrude_walls` (to generate `wall_solids`) must precede `cut_openings` (to create `walls_with_openings`).  
   - Observed in trajectory R10: `extrude_walls` (step 1) → `cut_openings` (step 5).  

2. **Room and Floor Dependencies**:  
   - `trace_rooms` (to produce `room_boundaries`) and `build_floor_slabs` are required to define spatial structure before final publication.  
   - Trajectory R10 confirmed `trace_rooms` (step 2) and `build_floor_slabs` (step 3) as prerequisites for `publish`.  

3. **Door Positioning**:  
   - `resolve_door_positions` (to generate `door_positions`) must occur before `cut_openings` to align openings with model coordinates.  
   - Trajectory R10 executed `resolve_door_positions` (step 4) → `cut_openings` (step 5).  

**Applicability**  
- These rules apply when the deliverable requires `complete_model` (room floors + walls with openings).  
- Starting_stock must include `wall_footprints`, `split_axes`, and `assembled_plan` (as in R10) to bypass earlier calibration/stitching steps.  

**Unresolved Cases**  
- **Untested Alternatives**:  
  - Could `calibrate_east_sheet`/`calibrate_west_sheet` be skipped if `east_metric`/`west_metric` are already in starting_stock? (Not ruled out; R10 did not require them.)  
  - Could `weld_endpoints` or `extract_wall_axes` be substituted for `split_axes`? (Unconfirmed; R10 used `split_axes` directly.)  

- **Ruled Out**:  
  - Repeating operations (e.g., rerunning `extrude_walls`) voids the candidate. Trajectory R10 avoided this by using single-use processing.  

**Trajectory Evidence**  
- R10: Steps 1–6 confirmed the sequence: `extrude_walls` → [reuse skill: wall-network-and-room-boundary-processing-pipeline | when: wall_axes and assembled_plan available | provides: room_boundaries] → `build_floor_slabs` → `resolve_door_positions` → `cut_openings` → `publish`.  
- Final inventory included all required artifacts (`floor_slabs`, `walls_with_openings`, `room_boundaries`).  

**Note**: This skill assumes starting_stock includes pre-calibrated metrics and assembled plans. Alternative workflows (e.g., manual calibration) remain untested.
