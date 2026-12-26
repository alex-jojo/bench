---
name: dependency-fp11-r03
description: |
  Skill: Door Position Resolution Dependency
---

### Skill: Door Position Resolution Dependency  
**Supported Rule**: To deliver `door_positions`, the sequence `calibrate_east_sheet → stitch_sheets → extract_wall_axes → split_intersections → weld_endpoints → trace_rooms → resolve_door_positions` is required.  
**Applicability**: Valid for trajectories where `starting_stock` includes `source_sheets` and at least one calibrated fragment (`east_metric` or `west_metric`).  
**Observations**:  
- Trajectory `R03` (FP11) confirms that resolving door positions (`door_positions`) depends on prior steps creating a coherent wall network (`wall_network`) and room boundaries (`room_boundaries`).  
- The `process_score` increments only after each step, indicating all predecessors are necessary.  
- The final `publish` action succeeds only after `door_positions` is available.  

**Untested Possibility**: Could `resolve_door_positions` bypass `trace_rooms` in alternative workflows?  
**Evidence Rules Out**: In `R03`, `trace_rooms` produces `room_boundaries`, which is a prerequisite for `resolve_door_positions` (implied by the step order and output dependencies).  

**Alternative Explanation**: If `wall_network` alone suffices for door positioning, `trace_rooms` might be optional. However, `R03`’s success depends on both `wall_network` and `room_boundaries`, suggesting both are required.  

**Caveat**: This rule applies to the specific instance `FP11` and may not generalize to all workflows.
