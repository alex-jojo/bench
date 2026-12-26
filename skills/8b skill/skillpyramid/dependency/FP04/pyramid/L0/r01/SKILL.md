---
name: dependency-fp04-r01
description: |
  Provisional Skill: Door Position Resolution via Room Tracing and Calibration
---

### Provisional Skill: Door Position Resolution via Room Tracing and Calibration  
**Supported Rules:**  
1. **Sequential Dependency:** To produce `door_positions`, the steps `trace_rooms` (generating `room_boundaries`) and `resolve_door_positions` must be executed in sequence.  
2. **Calibration Prerequisite:** `calibrate_mosaic` (producing `metric_mosaic`) is required before `trace_rooms` to align the plan for room boundary detection.  
3. **Wall Network Preparation:** `split_intersections`, `weld_endpoints`, and `extract_wall_axes` must precede `trace_rooms` to ensure a coherent wall network (`wall_network`).  

**Applicability:**  
This sequence applies when the starting inventory includes `assembled_plan` and `source_sheets`, and the target output is `door_positions`. The trajectory (R01) validates this path, as all steps were executed without failure, culminating in a successful publication.  

**Unresolved Cases:**  
- **Alternative Calibration Paths:** The use of `calibrate_mosaic` might not always be necessary if `assembled_plan` already contains metric data. However, the trajectory rules out skipping this step in this instance.  
- **Parallel Processing:** The order of `split_intersections` and `weld_endpoints` could theoretically be reordered, but the trajectory’s success confirms the observed sequence.  

**Evidence-Ruled Out:**  
- `resolve_door_positions` cannot be executed without `room_boundaries` (produced by `trace_rooms`).  
- `trace_rooms` requires a fully resolved wall network (`wall_network`), invalidating shortcuts like omitting `split_intersections` or `weld_endpoints`.  

**Caveat:** This skill is provisional and derived from a single successful trajectory. Variations in starting inventory or target outputs may necessitate adjustments.
