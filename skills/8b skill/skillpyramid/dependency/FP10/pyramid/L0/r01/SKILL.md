---
name: dependency-fp10-r01
description: |
  Provisional Skill: Door Position Resolution via Sequential Calibration and Wall Network Formation
---

### Provisional Skill: Door Position Resolution via Sequential Calibration and Wall Network Formation  
**Supported Rules**:  
1. **Calibration First**: `calibrate_mosaic` must precede `extract_wall_axes` and `split_intersections` to establish a metric reference frame.  
2. **Wall Network Dependency**: `resolve_door_positions` requires `wall_network` as input, which depends on `weld_endpoints` (joining endpoints) and `split_intersections` (splitting axes at junctions).  
3. **Publishing Condition**: `publish` is valid only when `door_positions` is in the inventory, confirmed by the `resolve_door_positions` step.  

**Applicability**:  
- This sequence applies to work orders requiring `door_positions` as the target output, starting with `assembled_plan` and `source_sheets` in the inventory.  
- The steps are ordered to ensure metric alignment (`calibrate_mosaic`) before wall geometry processing.  

**Unresolved Cases**:  
- **Alternative Order**: Could `extract_wall_axes` or `split_intersections` be reordered without `calibrate_mosaic`? The evidence rules this out in this instance, as `metric_mosaic` is a prerequisite for `split_intersections`.  
- **Missing Inputs**: If `assembled_plan` were absent, the calibration steps would fail, but this is not tested here.  

**Cited Trajectory**:  
- **R01**: The successful sequence (steps 1–6) confirms the dependency chain and validates the skill.  

**Note**: This skill is provisional; other sequences might work if dependencies are met, but this path is empirically validated.
