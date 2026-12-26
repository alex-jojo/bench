---
name: dependency-fp03-r13
description: |
  Sequence Requirement for Wall Openings with Room Boundary Prerequisite
---

### Sequence Requirement for Wall Openings  
**Purpose**  
Ensure `walls_with_openings` is produced by first generating `wall_solids` via `extrude_walls` and then applying `cut_openings` to those solids, after deriving room boundaries via `trace-rooms`.  

**When to Use**  
When `walls_with_openings` is the target deliverable, and `wall_solids` must be explicitly created before openings can be cut. Requires room boundaries for spatial alignment.  

**Inputs / Expected Context**  
- A valid `wall_network` derived from `split_intersections` and `weld_endpoints`.  
- [reuse skill: trace-rooms | when: wall_network is formed | provides: room_boundaries]  
- No direct dependencies on `assembled_plan` or calibration outputs.  

**Workflow**  
1. [reuse skill: trace-rooms | when: wall_network is formed | provides: room_boundaries]  
2. Invoke `extrude_walls` to generate `wall_solids` from the wall_network.  
3. Apply `cut_openings` to the `wall_solids` to produce `walls_with_openings`.  
4. Validate output presence in `available_outputs` before proceeding to dependent tasks.  

**Verification**  
Confirm `walls_with_openings` is listed in `available_outputs` after execution.  

**Constraints / Guardrails**  
- Requires a valid `wall_network` input; fails if walls are disconnected or incomplete.  
- Cannot bypass `extrude_walls` due to tool constraints; `cut_openings` only accepts `wall_solids`.  
- Single-use: Cannot be reapplied to the same wall network once executed.  
- Depends on `trace-rooms` for room boundary alignment; fails if `room_boundaries` is missing.  

**Output**  
`walls_with_openings` - Wall solids with scheduled openings for final deliverable.
