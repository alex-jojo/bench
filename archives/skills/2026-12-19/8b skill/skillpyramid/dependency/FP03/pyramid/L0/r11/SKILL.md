---
name: dependency-fp03-r11
description: |
  Provisional Skill: Door Position Resolution via Wall Network and Room Boundaries
---

### Provisional Skill: Door Position Resolution via Wall Network and Room Boundaries

**Supported Rules:**  
To deliver `door_positions`, the sequence `extract_wall_axes → split_intersections → weld_endpoints → trace_rooms → resolve_door_positions` is required. This chain establishes the wall network (`wall_network`) and room boundaries (`room_boundaries`) as prerequisites for locating openings.  

**Applicability:**  
This sequence is valid for work orders requiring `door_positions` when starting stock includes `assembled_plan`, `east_metric`, and `west_metric`. The trajectory confirms that `resolve_door_positions` produces the required output only after these prior steps.  

**Unresolved Cases:**  
- **Alternative dependency paths:** Could `resolve_door_positions` rely on `wall_solids` or `cut_openings` instead of `wall_network`? The evidence rules this out, as `walls_with_openings` is absent from the inventory.  
- **Reordering flexibility:** Could `trace_rooms` be performed before `split_intersections`? The trajectory’s success implies a specific order, but the rules do not explicitly prohibit alternative sequences.  

**Cited Observations:**  
- Trajectory R11’s step 5 produces `door_positions` only after `wall_network` (step 3) and `room_boundaries` (step 4) are available.  
- No irreparable failures occurred, confirming the sequence’s viability.  

**Note:** This skill does not guarantee success in all scenarios but is supported by the observed trajectory.
