---
name: dependency-fp10-r01
description: |
  Skill: Resolving Door Positions Requires Wall Network and Split Axes
---

### Skill: Resolving Door Positions Requires Wall Network and Split Axes  
**Supported Rules**:  
- **Sequence Dependency**: `resolve_door_positions` requires prior completion of `split_intersections` and `weld_endpoints` to establish a valid wall network.  
- **Calibration Prerequisite**: `calibrate_mosaic` must precede wall-axis extraction to align fragments into a unified metric framework.  
- **Inventory Sufficiency**: Starting with `assembled_plan` and `source_sheets` allows bypassing east/west calibration steps, as the mosaic is already aligned.  

**Observations**:  
- Trajectory **R01** successfully resolved `door_positions` after `split_intersections`, `weld_endpoints`, and `extract_wall_axes`, confirming these steps are necessary.  
- The absence of failed steps or voided candidates in R01 rules out irreparable errors in this sequence.  

**Unresolved Cases**:  
- **Alternative Path**: Could `resolve_door_positions` be applied directly to `wall_solids` without axis splitting? The evidence does not test this, so it remains unproven.  
- **Tool Redundancy**: The role of `calibrate_east_sheet`/`calibrate_west_sheet` is untested here, as the trajectory used `calibrate_mosaic` instead.  

**Applicability**: Valid for workflows where `assembled_plan` and `source_sheets` are preexisting, avoiding fragment-specific calibration.
