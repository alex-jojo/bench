---
name: dependency-fp04-r01
description: |
  Provisional Skill: Resolving Door Positions Requires Wall Network and Room Boundaries
---

### Provisional Skill: Resolving Door Positions Requires Wall Network and Room Boundaries

**Supported Rules:**  
To produce `door_positions`, the intermediate outputs `wall_network` and `room_boundaries` must be present in the inventory. This sequence was critical in the successful trajectory (R01), where these outputs were generated prior to invoking `resolve_door_positions`.  

**Applicability:**  
This rule applies to instances where the target deliverable is `door_positions` and the workflow includes assembling a wall network and defining room boundaries. The calibration of the mosaic (`calibrate_mosaic`) and other preprocessing steps (e.g., `split_intersections`, `weld_endpoints`, `trace_rooms`) are prerequisites but not directly required for resolving door positions.  

**Unresolved Cases:**  
- **Alternative Pathways:** The trajectory does not rule out scenarios where `door_positions` could be resolved without explicitly tracing rooms (e.g., if room boundaries are inferred from other data).  
- **Tool Dependencies:** The use of `calibrate_mosaic` in this case may not be universally necessary if the `assembled_plan` is already available from starting stock.  

**Observations from R01:**  
- `wall_network` (step 4) and `room_boundaries` (step 5) were confirmed as prerequisites for `resolve_door_positions` (step 6).  
- The absence of these outputs would have invalidated the candidate, as evidenced by the irreversible failure rule.  

**Caveats:**  
This skill is derived from a single successful trajectory and cannot establish universal rules. Other workflows may involve different dependencies or bypass certain steps under alternative conditions.
