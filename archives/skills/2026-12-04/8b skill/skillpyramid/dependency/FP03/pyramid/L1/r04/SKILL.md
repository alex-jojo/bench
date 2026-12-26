---
name: dependency-fp03-r04
description: |
  Cut openings in walls after resolving door positions using shared room boundary data
---

### Provisional Skill: **Cut Openings After Door Position Resolution**

**Purpose**  
Apply `cut_openings` to generate `walls_with_openings` using resolved door positions and room boundaries.

**When to Use**  
After `door_positions` and `room_boundaries` are available. Required when `walls_with_openings` is the target deliverable and `cut_openings` is the missing step.

**Inputs / Expected Context**  
- A fully formed wall network (`wall_network`) derived from `split_intersections` and `weld_endpoints`.  
- `door_positions` from prior `resolve_door_positions` execution.  
- `room_boundaries` from `trace-rooms` execution (implicitly required for spatial alignment).  

**Workflow**  
1. [reuse skill: trace-rooms | when: wall_network is available | provides: room_boundaries]  
2. Confirm `room_boundaries` is in `available_outputs` before proceeding.  
3. Execute `resolve_door_positions` to validate `door_positions` presence.  
4. Apply `cut_openings` to generate `walls_with_openings` from `door_positions` and `wall_network`.  
5. Validate `walls_with_openings` is listed in `available_outputs` before `publish`.  

**Verification**  
Confirm `walls_with_openings` appears in `available_outputs` after `cut_openings` execution.  

**Constraints / Guardrails**  
- Requires valid `wall_network` and `door_positions` inputs; fails if missing.  
- Cannot reapply `cut_openings` to the same wall network once executed.  
- `trace-rooms` must complete successfully before `resolve_door_positions`.  

**Output**  
`walls_with_openings` - Wall solids with scheduled openings aligned to room boundaries and door positions.
