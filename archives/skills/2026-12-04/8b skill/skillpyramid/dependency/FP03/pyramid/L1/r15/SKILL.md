---
name: dependency-fp03-r15
description: |
  Skill: Resolving Door Positions Requires Wall Data Integration and Room Boundaries
---

### Skill: Resolving Door Positions Requires Wall Data Integration and Room Boundaries  
**Purpose**  
Ensure door positions are resolved by first establishing room boundaries from wall networks, then using calibrated sheets and wall solids to locate openings in model coordinates.  

**When to Use**  
After wall networks are formed (`wall_network`) and before resolving door positions. Required when `door_positions` is needed but missing from the inventory.  

**Inputs / Expected Context**  
- A valid `wall_network` from `split_intersections` and `weld_endpoints`.  
- Calibrated sheets (`assembled_plan`, `east_metric`, `west_metric`).  
- Wall solids or footprints (`wall_solids`, `wall_footprints`).  

**Workflow**  
1. [reuse skill: trace-rooms | when: wall_network exists | provides: room_boundaries]  
2. Validate `room_boundaries` is in `available_outputs` before proceeding.  
3. Invoke `resolve_door_positions` using `wall_solids` and calibrated sheets to generate `door_positions`.  
4. Confirm `door_positions` is listed in `available_outputs` before `publish`.  

**Verification**  
- Check `room_boundaries` appears in `available_outputs` after step 1.  
- Confirm `door_positions` is present before attempting `publish`.  

**Constraints / Guardrails**  
- Requires a complete `wall_network` for `trace_rooms`; fails if walls are disconnected.  
- Cannot reapply `trace_rooms` to the same network after execution.  
- `resolve_door_positions` depends on both `room_boundaries` and calibrated wall data.  

**Output**  
`door_positions` - Scheduled door openings located in model coordinates for wall solids.
