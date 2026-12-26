---
name: dependency-fp02-r01
description: |
  Skill: Sequential Calibration and Wall Network Preparation for Door Positioning
---

### Skill: Sequential Calibration and Wall Network Preparation for Door Positioning  
**Applicability**: This skill applies when the target deliverable is `door_positions`, and the starting inventory includes `assembled_plan` and `source_sheets`. The sequence of operations ensures the necessary geometric and metric alignment for resolving door positions.  

**Supported Rules**:  
1. **Calibration First**: `calibrate_mosaic` must precede `extract_wall_axes` to establish a unified metric framework (`metric_mosaic`).  
2. **Axis Preparation**: `extract_wall_axes` → `split_intersections` → `weld_endpoints` is required to create a coherent `wall_network` for door positioning.  
3. **Final Resolution**: `resolve_door_positions` depends on `assembled_plan` and the fully resolved `wall_network`.  

**Observations**:  
- In trajectory R01, the sequence successfully produced `door_positions` without conflicts.  
- The workflow rules out skipping `calibrate_mosaic` or `split_intersections`, as their outputs are prerequisites for subsequent steps.  

**Unresolved Cases**:  
- Alternative paths (e.g., using `calibrate_east_sheet`/`calibrate_west_sheet` instead of `calibrate_mosaic`) may exist but are not tested here.  
- If `wall_network` is pre-existing, `split_intersections` and `weld_endpoints` could be omitted, but this is unverified.  

**Caveat**: This sequence works under the recorded conditions (starting stock and tool availability). Generalization requires validation in other contexts.
