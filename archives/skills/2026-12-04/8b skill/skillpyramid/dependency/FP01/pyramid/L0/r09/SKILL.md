---
name: dependency-fp01-r09
description: |
  Provisional Skill: Floor-Plan Completion Sequence
---

### Provisional Skill: Floor-Plan Completion Sequence  
**Supported Rules**:  
1. **Wall Construction Hierarchy**:  
   - `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` must occur in sequence to generate `walls_with_openings`.  
   - **Observation**: Trajectory R09 confirms this chain (steps 1–4), producing `walls_with_openings` as a prerequisite for room tracing and floor slabs.  

2. **Room and Floor Integration**:  
   - `trace_rooms` (step 5) and `build_floor_slabs` (step 6) depend on prior wall and door processing.  
   - **Observation**: These steps are executed after `walls_with_openings`, ensuring room boundaries and floor slabs align with structural elements.  

3. **Final Publication Dependency**:  
   - `publish` requires all artifacts (`floor_slabs`, `walls_with_openings`, `room_boundaries`, etc.) to be present.  
   - **Observation**: Trajectory R09’s successful publication (step 7) validates this dependency.  

**Unresolved Cases**:  
- **Alternative Order**: Could `build_floor_slabs` precede `trace_rooms`? The trajectory does not test this, but the evidence rules out skipping `trace_rooms` if room boundaries are required for floor slab alignment.  
- **Calibration Omission**: The starting stock includes `east_metric` and `west_metric` but no calibration tools (`calibrate_east_sheet`, etc.). This may indicate pre-calibrated fragments, but the absence of `metric_mosaic` suggests stitching or calibration is not required here.  

**Applicability**: This sequence applies when starting stock includes `assembled_plan`, `split_axes`, `wall_network`, and calibrated fragments (`east_metric`, `west_metric`). If these are absent, additional steps (e.g., `stitch_sheets`, `calibrate_mosaic`) may be needed.  

**Citation**: Trajectory R09 (steps 1–7) establishes this workflow as valid under the given conditions.
