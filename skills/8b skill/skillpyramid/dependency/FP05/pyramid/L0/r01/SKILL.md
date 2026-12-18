---
name: dependency-fp05-r01
description: |
  Provisional Skill: Resolving Door Positions Requires Wall Network Formation
---

### Provisional Skill: Resolving Door Positions Requires Wall Network Formation

**Supported Rule**:  
To achieve the target output `door_positions`, the trajectory demonstrates that **resolving door positions** (`resolve_door_positions`) must follow the creation of a **wall network** (`wall_network`). This is evidenced by the sequence in trajectory R01, where `weld_endpoints` (producing `wall_network`) precedes `resolve_door_positions` (producing `door_positions`). The wall network is critical for locating openings in model coordinates.

**Applicability**:  
This rule applies when the deliverable requires `door_positions` and the workflow includes assembling wall data (e.g., via `stitch_sheets`, `extract_wall_axes`, `split_intersections`, and `weld_endpoints`). It assumes the availability of calibrated fragments (`east_metric`, `west_metric`) and an assembled plan (`assembled_plan`).

**Unresolved Cases**:  
- **Alternative Pathways**: The trajectory does not use `extrude_walls` or `build_floor_slabs`, yet achieves the target. This suggests that wall network formation alone may suffice for resolving door positions, but further testing is required to confirm if this is a general rule or an instance-specific exception.  
- **Dependency Scope**: The rule does not address whether `build_wall_footprints` or `trace_rooms` are required in other scenarios, as these steps were absent in R01.  

**Ruled Out Possibility**:  
The evidence rules out the necessity of `extrude_walls` or `build_floor_slabs` for resolving door positions in this instance. However, this does not invalidate their use in other workflows, as the single example cannot establish an "always" rule.  

**Citation**:  
Trajectory R01 (FP05) confirms that `resolve_door_positions` succeeds when `wall_network` is present, with no reliance on floor slab or wall solid operations.
