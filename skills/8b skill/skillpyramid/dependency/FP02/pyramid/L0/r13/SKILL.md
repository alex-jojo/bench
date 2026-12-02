---
name: dependency-fp02-r13
description: |
  Skill: Door Position Resolution Dependency
---

### Skill: Door Position Resolution Dependency  
**Supported Rule:** To deliver `door_positions`, the `resolve_door_positions` tool must be executed **after** `wall_solids` are generated and **before** submission.  
**Applicability:** This rule applies when the required output `door_positions` is missing from the inventory at submission time, as observed in trajectory `R13`.  
**Unresolved Case:** The trajectory omitted `resolve_door_positions`, leaving `door_positions` unproduced. This does not confirm whether `resolve_door_positions` requires additional inputs (e.g., `wall_network` or `split_axes`) beyond `wall_solids`.  
**Observations:**  
- Trajectory `R13` failed because `door_positions` was absent when `publish` was called.  
- `wall_solids` existed but were not linked to door positioning.  
- The absence of `resolve_door_positions` in the steps directly correlates with the missing output.  
**Alternative Explanation:** The failure might also stem from an untested interaction where `resolve_door_positions` depends on calibration steps (e.g., `calibrate_east_sheet`/`calibrate_west_sheet`) not accounted for in this instance.
