---
name: dependency-fp11-r03
description: |
  Provisional Skill: Door Position Calibration Workflow
---

### Provisional Skill: Door Position Calibration Workflow  
**Applicable when**: The deliverable requires `door_positions` from a fragmented plan with pre-existing `west_metric` and `source_sheets`.  

**Observed dependencies**:  
1. **Calibrate east fragment** (`calibrate_east_sheet`) to produce `east_metric` (required for stitching).  
2. **Stitch fragments** (`stitch_sheets`) to create `assembled_plan` (combines `east_metric` and `west_metric`).  
3. **Extract wall axes** (`extract_wall_axes`) → **Split intersections** (`split_intersections`) → **Weld endpoints** (`weld_endpoints`) to form `wall_network`.  
4. **Trace rooms** (`trace_rooms`) to define `room_boundaries` (context for door placement).  
5. **Resolve door positions** (`resolve_door_positions`) to finalize `door_positions`.  

**Evidence rules out**:  
- Reusing `west_metric` alone without calibrating the east fragment (`calibrate_east_sheet`) is insufficient for `assembled_plan`.  
- Skipping `split_intersections` or `weld_endpoints` voids the wall network required for room tracing.  

**Untested possibilities**:  
- Alternative paths using pre-calibrated `metric_mosaic` (if `calibrate_mosaic` were available).  
- Direct use of `source_sheets` for door positioning (not validated here).  

**Trajectory ID**: R03  
**Key observation**: All steps from `calibrate_east_sheet` to `publish` were executed in sequence, confirming the necessity of intermediate geometric assembly (`assembled_plan`, `wall_network`) before resolving door positions.  

**Note**: This sequence assumes `west_metric` is already present in `starting_stock`. If both fragments require calibration, additional steps would be needed.
